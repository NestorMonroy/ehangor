"""Mide las poblaciones de la 1.4.3 (instrucción, §207 a §209) en un commit.

Cada métrica lleva su población (denominador) y la orden que la obtiene. La
configuración se materializa en un *worktree* desprendido (``git worktree
add --detach``) dentro de ``--scratch`` y se elimina al terminar; los
verificadores que se ejecutan son los de esa misma configuración
(``tools/`` del commit medido), con el intérprete indicado.

Uso, desde cualquier directorio:

    python3 -I measure-execution-metrics.py --repo <repo> --base <sha> \
        --rev <sha> --python <venv>/bin/python --output <salida.json> \
        [--scratch <directorio>] [--run-gates]

Hasta ``1271fa2`` el árbol se extraía con ``git archive`` y se indexaba en un
repositorio temporal sin commits (resultados de ``5d15513`` y ``37adc62``); el
*worktree* desprendido da además commit y rama al registro de ``run_checks``.

Las métricas de estado del repositorio (ramas, worktrees, stashes) no son
propiedad de un commit: se miden en el momento de la ejecución y se marcan
con ``measured_at``.
"""

import argparse
import csv
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

VIEW = "doc/engineering/document-disposition.rst"
MANIFEST_REQUIRED = (
    "activity",
    "objective",
    "provenance",
    "reproduction",
    "limitations",
    "target_authorities",
    "integration",
    "disposition",
)
ADR_DISPOSITIONS = (
    "RETAIN",
    "RESTRICT",
    "REVALIDATE",
    "SUPERSEDE",
    "DEFER",
    "RETIRE",
    "HISTORICAL",
)


def git(repo: Path, *arguments: str) -> str:
    """Salida de una orden de git en el repositorio."""
    return subprocess.run(
        ["git", "-C", str(repo), *arguments],
        capture_output=True,
        text=True,
        check=True,
    ).stdout


def metric(value, population: str, command: str, note: str = "") -> dict:
    """Métrica con su valor, su población (denominador) y su orden."""
    entry = {"value": value, "population": population, "command": command}
    if note:
        entry["note"] = note
    return entry


def materialize(repo: Path, rev: str, target: Path) -> None:
    """Crea un worktree desprendido del commit en ``target``."""
    git(repo, "worktree", "add", "--detach", "--quiet", str(target), rev)


def dispose(repo: Path, target: Path) -> None:
    """Elimina el worktree desprendido y su registro."""
    subprocess.run(
        ["git", "-C", str(repo), "worktree", "remove", "--force", str(target)],
        capture_output=True,
    )
    subprocess.run(["git", "-C", str(repo), "worktree", "prune"], capture_output=True)


def configuration(repo: Path, base: str, rev: str) -> dict:
    """Métricas de configuración: commits, archivos y regeneraciones."""
    result = {}
    result["commits_reachable"] = metric(
        int(git(repo, "rev-list", "--count", rev)),
        f"commits alcanzables desde {rev}",
        f"git rev-list --count {rev}",
    )
    result["commits_since_base"] = metric(
        int(git(repo, "rev-list", "--count", f"{base}..{rev}")),
        f"commits en {base}..{rev}",
        f"git rev-list --count {base}..{rev}",
    )
    result["merges_since_base"] = metric(
        int(git(repo, "rev-list", "--count", "--merges", f"{base}..{rev}")),
        f"commits de fusión en {base}..{rev}",
        f"git rev-list --count --merges {base}..{rev}",
    )
    first_parent = git(repo, "rev-list", "--first-parent", f"{base}..{rev}").split()
    result["first_parent_commits_since_base"] = metric(
        len(first_parent),
        f"commits de la línea de integración (first-parent) en {base}..{rev}",
        f"git rev-list --first-parent {base}..{rev}",
    )
    tracked = git(repo, "ls-tree", "-r", "--name-only", rev).splitlines()
    result["tracked_files"] = metric(
        len(tracked),
        f"archivos versionados en el árbol de {rev}",
        f"git ls-tree -r --name-only {rev}",
    )
    status = Counter()
    outside_doc = Counter()
    for line in git(repo, "diff", "--name-status", "-M", base, rev).splitlines():
        fields = line.split("\t")
        kind = fields[0][0]
        status[kind] += 1
        path = fields[-1]
        if not path.startswith("doc/"):
            top = path.split("/")[0] if "/" in path else path
            outside_doc[top] += 1
    result["files_changed_since_base"] = metric(
        {
            "total": sum(status.values()),
            "by_status": dict(sorted(status.items())),
            "outside_doc_by_top_level": dict(sorted(outside_doc.items())),
        },
        f"rutas distintas entre {base} y {rev} (renombrados detectados con -M)",
        f"git diff --name-status -M {base} {rev}",
        "Archivos modificados no equivalen a conocimiento preservado (§208)",
    )
    regenerations = [
        commit
        for commit in first_parent
        if subprocess.run(
            [
                "git",
                "-C",
                str(repo),
                "diff",
                "--quiet",
                f"{commit}^1",
                commit,
                "--",
                VIEW,
            ]
        ).returncode
        == 1
    ]
    off_line = [
        commit
        for commit in git(
            repo, "log", "--no-merges", "--format=%H", f"{base}..{rev}", "--", VIEW
        ).split()
        if commit not in first_parent
    ]
    result["view_regenerations"] = metric(
        {
            "integration_line": len(regenerations),
            "integration_line_commits": [c[:7] for c in regenerations],
            "branch_commits_outside_integration_line": len(off_line),
            "branch_commits": [c[:7] for c in off_line],
        },
        f"commits de {base}..{rev} que cambian {VIEW}: los de la línea first-parent "
        "(frente a su primer padre) y los commits sin fusión de las ramas",
        f"git diff --quiet <c>^1 <c> -- {VIEW}; "
        f"git log --no-merges {base}..{rev} -- {VIEW}",
        "Un commit de rama que cambia la vista puede ser una renombración delegada "
        "(semantic-document-identity), no una regeneración indebida",
    )
    return result


def repository_state(repo: Path) -> dict:
    """Estado del repositorio en el momento de la medición."""
    now = datetime.now(UTC).isoformat(timespec="seconds")
    branches = git(repo, "branch", "--format=%(refname:short)").split()
    remotes = git(repo, "branch", "-r", "--format=%(refname:short)").split()
    worktrees = [
        line
        for line in git(repo, "worktree", "list", "--porcelain").splitlines()
        if line.startswith("worktree ")
    ]
    stashes = git(repo, "stash", "list").splitlines()
    return {
        "measured_at": now,
        "local_branches": metric(len(branches), "ramas locales", "git branch"),
        "local_branch_names": branches,
        "remote_branches": metric(
            len(remotes), "ramas remotas conocidas", "git branch -r"
        ),
        "worktrees": metric(
            len(worktrees), "worktrees registrados", "git worktree list"
        ),
        "stashes": metric(len(stashes), "entradas de stash", "git stash list"),
    }


def manifests(tree: Path) -> list[dict]:
    """Manifiestos de las carpetas de actividad del árbol."""
    found = []
    for path in sorted((tree / ".agents" / "workspace").glob("*/manifest.json")):
        try:
            found.append({"activity": path.parent.name, **json.loads(path.read_text())})
        except json.JSONDecodeError:
            found.append({"activity": path.parent.name, "invalid": True})
    return found


def knowledge(tree: Path, python: str) -> dict:
    """Métricas de conocimiento preservado del Persistent Agent Workspace."""
    workspace = tree / ".agents" / "workspace"
    result = {}
    folders = (
        sorted(p for p in workspace.glob("*") if p.is_dir())
        if workspace.exists()
        else []
    )
    result["workspace_activities"] = metric(
        {
            "folders": len(folders),
            "with_manifest": sum((p / "manifest.json").exists() for p in folders),
            "with_readme": sum((p / "README.md").exists() for p in folders),
            "with_assignment": sum((p / "assignment.md").exists() for p in folders),
        },
        "carpetas de .agents/workspace/",
        "ls .agents/workspace/*/{manifest.json,README.md,assignment.md}",
    )
    found = manifests(tree)
    incomplete = {
        entry["activity"]: [k for k in MANIFEST_REQUIRED if k not in entry]
        for entry in found
        if any(k not in entry for k in MANIFEST_REQUIRED)
    }
    result["manifest_required_fields"] = metric(
        {
            "manifests": len(found),
            "complete": len(found) - len(incomplete),
            "incomplete": incomplete,
            "folders_without_manifest": [
                p.name for p in folders if not (p / "manifest.json").exists()
            ],
        },
        "manifest.json de .agents/workspace/ frente a los ocho campos obligatorios "
        "de la coordinación de agentes, §19.5",
        "json: claves activity, objective, provenance, reproduction, limitations, "
        "target_authorities, integration, disposition",
    )
    result["workspace_verifier"] = workspace_verifier(tree, python, folders)
    inventory = workspace / "recovery-inventory" / "inventory.tsv"
    if inventory.exists():
        with inventory.open(newline="") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        with_activity = Counter(
            r["disposition"] for r in rows if r["activity"] != "(sin actividad)"
        )
        directories = Counter(
            r["disposition"] for r in rows if r["activity"] == "(sin actividad)"
        )
        result["recovery_inventory"] = metric(
            {
                "rows": len(rows),
                "artifacts_with_activity": dict(sorted(with_activity.items())),
                "tmp_directories_without_activity": dict(sorted(directories.items())),
            },
            "filas de recovery-inventory/inventory.tsv (artefactos con actividad y "
            "directorios de /tmp sin actividad; unidades no comparables entre sí)",
            "csv.DictReader(inventory.tsv, delimiter='\\t'), columna disposition",
        )
    else:
        result["recovery_inventory"] = metric(
            None, "inventory.tsv", "—", "No existe en esta configuración"
        )
    verification = workspace / "recovery-inventory" / "verification.json"
    if verification.exists():
        data = json.loads(verification.read_text())
        results = Counter(
            v.get("result") for v in data.get("reproductions", {}).values()
        )
        registered = data.get("registered_population", {})
        result["reproductions"] = metric(
            {
                "evidences": len(data.get("reproductions", {})),
                "by_result": dict(sorted(results.items())),
                "own_means_registered_found_matching": registered.get(
                    "own_means_found_matching"
                ),
                "own_means_registered_mismatching": registered.get(
                    "own_means_found_mismatching"
                ),
            },
            "evidencias con reproducción registrada en "
            "recovery-inventory/verification.json",
            "json: reproductions[*].result; registered_population",
            "Ninguna repite la inferencia de modelos: IDENTICAL es reproducción de la "
            "finalización o de un experimento sintético",
        )
    else:
        result["reproductions"] = metric(
            None, "verification.json", "—", "No existe en esta configuración"
        )
    return result


def workspace_verifier(tree: Path, python: str, folders: list[Path]) -> dict:
    """Carpetas que pasan ``check_agent_workspace --git`` del propio commit."""
    if not (tree / "tools/governance/check_agent_workspace.py").exists():
        return metric(
            None,
            "carpetas de .agents/workspace/ frente a check_agent_workspace --git",
            "—",
            "El verificador no existe en esta configuración",
        )
    run = subprocess.run(
        [python, "-m", "tools.governance.check_agent_workspace", "--git"],
        cwd=tree,
        capture_output=True,
        text=True,
    )
    lines = run.stdout.strip().splitlines()
    names = {p.name for p in folders}
    failing = sorted(
        {
            line.split(":", 1)[0]
            for line in lines
            if ":" in line
            and line.split(":", 1)[0] in names
            and "undeclared file" not in line
        }
    )
    return metric(
        {
            "exit": run.returncode,
            "summary": lines[-1] if lines else "",
            "folders": len(folders),
            "passing": len(folders) - len(failing),
            "failing": failing,
        },
        "carpetas de .agents/workspace/ comprobadas por el verificador del commit",
        "python -m tools.governance.check_agent_workspace --git",
    )


def agents(tree: Path) -> dict:
    """Métricas de roles, Skills y asignaciones."""
    base = tree / ".agents"
    roles = (
        sorted(p.stem for p in (base / "roles").glob("*.md")) if base.exists() else []
    )
    skills = (
        sorted(p.parent.name for p in (base / "skills").glob("*/SKILL.md"))
        if base.exists()
        else []
    )
    declared = Counter()
    found = manifests(tree)
    for entry in found:
        value = entry.get("roles") or entry.get("role")
        values = value if isinstance(value, list) else [value] if value else []
        for item in values:
            declared[str(item)] += 1
    return {
        "roles_defined": metric(
            len(roles), "contratos en .agents/roles/*.md", "ls .agents/roles/*.md"
        ),
        "skills_defined": metric(
            len(skills),
            "Skills en .agents/skills/*/SKILL.md",
            "ls .agents/skills/*/SKILL.md",
        ),
        "roles_declared_in_manifests": metric(
            dict(sorted(declared.items())),
            f"campos role/roles de los {len(found)} manifest.json "
            "de .agents/workspace/",
            "json: manifest.json role | roles",
            "Solo manifiestos que declaran rol; no cuenta instancias de agente",
        ),
        "assignments": metric(
            sum(1 for _ in (base / "workspace").glob("*/assignment.md"))
            if base.exists()
            else 0,
            "archivos assignment.md en .agents/workspace/",
            "ls .agents/workspace/*/assignment.md",
            "Una asignación también puede entregarse como texto del encargo "
            "sin archivo",
        ),
    }


def unique_table_identifiers(text: str, prefix: str) -> set[str]:
    """Identificadores distintos en la primera celda de filas de tablas."""
    return set(re.findall(rf"^   \* - ({prefix}\d+)\b", text, flags=re.MULTILINE))


def domain_and_requirements(tree: Path, python: str) -> dict:
    """Poblaciones del dominio y de los requisitos."""
    result = {}
    model = (tree / "doc/analysis/domain-model.rst").read_text()
    for key, prefix, label in (
        ("concepts", "DC-", "conceptos (DC-NN)"),
        ("relations", "RC-", "relaciones (RC-NN)"),
        ("invariants", "IN-", "invariantes (IN-NN)"),
        ("questions", "Q", "preguntas (QN)"),
    ):
        result[key] = metric(
            len(unique_table_identifiers(model, prefix)),
            f"identificadores distintos de {label} en la primera celda de filas de "
            "tablas de doc/analysis/domain-model.rst",
            rf"re.findall(r'^   \* - ({prefix}\d+)\b', domain-model.rst)",
        )
    with tempfile.TemporaryDirectory() as scratch:
        output = Path(scratch) / "requirements.json"
        subprocess.run(
            [
                python,
                "-m",
                "tools.requirements.requirements_sources",
                "--root",
                ".",
                "--json",
                str(output),
            ],
            cwd=tree,
            check=True,
            capture_output=True,
        )
        population = json.loads(output.read_text())["population"]
    result["requirements_population"] = metric(
        population,
        "poblaciones del modelo de requisitos (UC, FR, BR, SUP, D, R…)",
        "python -m tools.requirements.requirements_sources --root . --json <salida>",
    )
    classification = (
        tree / "doc/requirements/requirements-classification.rst"
    ).read_text()
    match = re.search(r"^6\.2 Inventario\n.*?(?=^6\.3 )", classification, re.S | re.M)
    entries = len(re.findall(r"^   \* - ", match.group(0), re.M)) - 1 if match else 0
    result["technology_conditioned_entries"] = metric(
        entries,
        "filas de datos de la tabla de requirements-classification.rst §6.2",
        "filas '   * - ' entre '6.2 Inventario' y '6.3 ' menos la cabecera",
        "Una entrada puede agrupar varios identificadores (§6.3)",
    )
    return result


def architecture(tree: Path, repo: Path, base: str, rev: str) -> dict:
    """ADR, disposiciones de la auditoría y renombrados."""
    decisions = tree / "doc/architecture/decisions"
    adrs = sorted(decisions.glob("adr-*.rst"))
    index = (decisions / "index.rst").read_text()
    audit = index.split("Auditoría de revalidación", 1)
    dispositions = Counter()
    if len(audit) == 2:
        for value in re.findall(r"^     - ``([A-Z]+)``$", audit[1], re.M):
            if value in ADR_DISPOSITIONS:
                dispositions[value] += 1
    renames = Counter()
    for line in git(repo, "diff", "--name-status", "-M", base, rev).splitlines():
        fields = line.split("\t")
        if fields[0].startswith("R"):
            renames[Path(fields[2]).suffix or "(sin extensión)"] += 1
    references = (
        tree
        / ".agents/workspace/semantic-document-identity/findings/updated-references.tsv"
    )
    reference_rows = (
        max(0, len(references.read_text().splitlines()) - 1)
        if references.exists()
        else None
    )
    return {
        "adr_files": metric(
            len(adrs), "archivos adr-*.rst", "ls doc/architecture/decisions/adr-*.rst"
        ),
        "adr_audit_dispositions": metric(
            dict(sorted(dispositions.items())),
            "filas de la tabla de auditoría de decisions/index.rst con disposición",
            "regex '^     - ``DISPOSICIÓN``$' tras 'Auditoría de revalidación'",
        ),
        "renamed_paths_since_base": metric(
            dict(sorted(renames.items())),
            f"renombrados detectados por git diff -M entre {base} y {rev}",
            f"git diff --name-status -M {base} {rev} | grep ^R",
        ),
        "updated_reference_rows": metric(
            reference_rows,
            "filas de semantic-document-identity/findings/updated-references.tsv",
            "wc -l menos la cabecera",
        ),
    }


def compliance(tree: Path, python: str) -> dict:
    """Obligaciones de la matriz de cumplimiento por instrucción y veredicto."""
    run = subprocess.run(
        [python, "-m", "tools.governance.check_compliance", "--root", "."],
        cwd=tree,
        capture_output=True,
        text=True,
    )
    matrix = (tree / "doc/project-management/compliance-matrix.rst").read_text()
    block = matrix.split(".. compliance-metrics:start", 1)[1].split(
        ".. compliance-metrics:end"
    )[0]
    rows = re.findall(r"^   \* - (.+?)\n((?:     - .*\n)+)", block, re.M)
    header, by_instruction = None, {}
    for first, rest in rows:
        cells = [first.strip()] + [
            c.strip() for c in re.findall(r"^     - (.*)$", rest, re.M)
        ]
        if header is None:
            header = cells
            continue
        if cells[0] in ("Instrucción",) or len(cells) != len(header):
            break
        by_instruction[cells[0]] = dict(zip(header[1:], cells[1:], strict=True))
        if cells[0] == "Total":
            # Fin de la primera tabla (obligaciones); la siguiente cuenta
            # criterios con las mismas columnas y no se mezcla.
            break
    instr = re.findall(r"I143-\d+", matrix)
    return {
        "obligations": metric(
            {
                "check_compliance_exit": run.returncode,
                "output": run.stdout.strip().splitlines()[-2:],
                "by_instruction": by_instruction,
            },
            "obligaciones de la matriz de cumplimiento "
            "(tabla generada §3.1, primera tabla)",
            "python -m tools.governance.check_compliance --root .; "
            "tabla compliance-metrics",
        ),
        "i143_rows": metric(
            len(set(instr)),
            "identificadores I143-NNN distintos en compliance-matrix.rst",
            "re.findall(r'I143-\\d+', compliance-matrix.rst)",
        ),
    }


def quality(
    tree: Path,
    python: str,
    run_gates: bool,
    scratch: Path,
    audit_range: tuple[Path, str],
) -> dict:
    """Pruebas, hallazgos de auditoría y, si se pide, las siete verificaciones."""
    environment = {
        **os.environ,
        "PATH": f"{Path(python).parent}{os.pathsep}{os.environ['PATH']}",
    }
    collect = subprocess.run(
        [python, "-m", "pytest", "--collect-only", "-q"],
        cwd=tree,
        capture_output=True,
        text=True,
        env=environment,
    )
    summary = [
        line
        for line in collect.stdout.splitlines()
        if "collected" in line or "selected" in line
    ]
    result = {
        "tests_collected": metric(
            summary[-1] if summary else collect.stdout.strip().splitlines()[-1:],
            "pruebas recogidas por pytest con la configuración del commit "
            "(pyproject.toml)",
            "python -m pytest --collect-only -q",
        )
    }
    result["independent_audits"] = independent_audits(tree, *audit_range)
    if run_gates:
        record = scratch / "checks.json"
        run = subprocess.run(
            [python, "-m", "tools.verification.run_checks", "--record", str(record)],
            cwd=tree,
            capture_output=True,
            text=True,
            env=environment,
        )
        data = json.loads(record.read_text()) if record.exists() else {}
        result["gates"] = metric(
            {"exit": run.returncode, "record": data},
            "siete verificaciones de tools.verification.run_checks "
            "sobre el árbol extraído",
            "python -m tools.verification.run_checks --record <salida>",
            "Worktree desprendido del commit medido",
        )
    return result


AUDIT_FINDING = re.compile(r"^### (A[CPST]-\d+)\b", re.M)
DISPOSITION_ROW = re.compile(
    r"^\| *(A[CPST]-\d+)[^|]*\|(?:[^|]*\|)? *"
    r"(CORRECTED|PARTIALLY_CORRECTED|NOT_CORRECTED|REJECTED)\b",
    re.M,
)


def independent_audits(tree: Path, repo: Path, base: str) -> dict:
    """Auditorías de la ejecución, sus hallazgos y las disposiciones registradas."""
    folder = tree / ".agents/workspace/independent-audit/findings"
    audits = {}
    for path in sorted(folder.glob("audit-*-*.md")) if folder.exists() else []:
        audited = path.stem.rsplit("-", 1)[-1]
        inside = (
            subprocess.run(
                ["git", "-C", str(repo), "merge-base", "--is-ancestor", base, audited],
                capture_output=True,
            ).returncode
            == 0
            and audited != base[: len(audited)]
        )
        if inside:
            audits[path.name] = sorted(set(AUDIT_FINDING.findall(path.read_text())))
    findings = {f for ids in audits.values() for f in ids}
    dispositions: dict[str, str] = {}
    for path in sorted((tree / ".agents/workspace").glob("*/findings/*.md")):
        for finding, value in DISPOSITION_ROW.findall(path.read_text()):
            if finding in findings:
                dispositions[finding] = value
    return metric(
        {
            "audits": {name: len(ids) for name, ids in audits.items()},
            "findings": len(findings),
            "dispositions": dict(sorted(Counter(dispositions.values()).items())),
            "without_disposition_row": sorted(findings - set(dispositions)),
        },
        f"informes audit-<tipo>-<sha>.md de independent-audit/findings/ con <sha> "
        f"posterior a {base[:7]}; hallazgos '### Ax-NN'; filas de disposición "
        "'| Ax-NN … | ESTADO' en findings/*.md del workspace",
        "regex sobre los informes y las tablas de disposición",
        "Una disposición registrada fuera de una tabla de findings/ (p. ej. en el "
        "registro de ejecuciones) no se cuenta",
    )


def main() -> int:
    """Punto de entrada."""
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--base", required=True)
    parser.add_argument("--rev", required=True)
    parser.add_argument("--python", required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--run-gates", action="store_true")
    parser.add_argument("--scratch", type=Path, default=None)
    arguments = parser.parse_args()
    repo = arguments.repo.resolve()
    # Ruta absoluta sin resolver enlaces: el intérprete de un entorno virtual es
    # un enlace y resolverlo saldría del entorno; los verificadores se ejecutan
    # con cwd en el worktree, donde una ruta relativa no existe.
    arguments.python = os.path.abspath(arguments.python)
    rev = git(repo, "rev-parse", arguments.rev).strip()
    base = git(repo, "rev-parse", arguments.base).strip()
    state = repository_state(repo)
    if arguments.scratch:
        arguments.scratch.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(
        prefix="metrics-", dir=arguments.scratch
    ) as scratch:
        tree = Path(scratch) / "tree"
        materialize(repo, rev, tree)
        try:
            result = {
                "rev": rev,
                "base": base,
                "measured_at": datetime.now(UTC).isoformat(timespec="seconds"),
                "method": "detached worktree (git worktree add --detach)",
                "configuration": configuration(repo, base, rev),
                "repository_state": state,
                "knowledge": knowledge(tree, arguments.python),
                "agents": agents(tree),
                "architecture": architecture(tree, repo, base, rev),
                "domain_and_requirements": domain_and_requirements(
                    tree, arguments.python
                ),
                "compliance": compliance(tree, arguments.python),
                "quality": quality(
                    tree,
                    arguments.python,
                    arguments.run_gates,
                    Path(scratch),
                    (repo, base),
                ),
            }
        finally:
            dispose(repo, tree)
    arguments.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
