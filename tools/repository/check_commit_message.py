"""Comprueba un mensaje de commit con las convenciones del proyecto.

Reglas de Tim Pope: asunto de 50 caracteres como máximo, en mayúscula y sin
punto final; una línea en blanco tras el asunto; líneas del cuerpo de 72
caracteres como máximo. Política del proyecto: sin remolques (trailers) de
Git, como `Co-Authored-By:`, `Signed-off-by:` o un identificador de sesión (`<Nombre>-Session:`); se rechaza
una línea con uno de esos nombres y un último párrafo formado solo por líneas
con forma de remolque (`Nombre-Compuesto: valor`).

Uso, desde la raíz del repositorio (Linux o Windows):

    uv run python tools/repository/check_commit_message.py RUTA_DEL_MENSAJE

Termina con 0 si el mensaje cumple las reglas, con 1 si no, y con 2 (sin
veredicto) si el archivo no existe o no se puede leer como UTF-8; escribe el
asunto, su longitud y los incumplimientos.
"""

import re
import sys
from pathlib import Path

MAX_SUBJECT_LENGTH = 50
MAX_BODY_LINE_LENGTH = 72
KNOWN_TRAILER = re.compile(
    r"^(?:co-authored-by|signed-off-by|[a-z]+-session|generated-by|assisted-by"
    r"|reviewed-by|acked-by|helped-by|change-id)\s*:",
    re.IGNORECASE,
)
TRAILER_SHAPE = re.compile(r"^[A-Za-z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)+: \S")


def trailer_lines(lines: list[str]) -> list[str]:
    """Líneas del cuerpo que son remolques de Git."""
    body = lines[2:]
    known = [line for line in body if KNOWN_TRAILER.match(line)]
    paragraphs = "\n".join(body).strip("\n").split("\n\n")
    last = [line for line in paragraphs[-1].split("\n") if line] if body else []
    shaped = last if last and all(TRAILER_SHAPE.match(line) for line in last) else []
    return list(dict.fromkeys([*known, *shaped]))


def commit_message_problems(message: str) -> list[str]:
    """Incumplimientos de las reglas en el texto del mensaje; vacía si cumple."""
    lines = message.rstrip("\n").split("\n")
    subject = lines[0]
    problems: list[str] = []
    if len(subject) > MAX_SUBJECT_LENGTH:
        problems.append(
            f"subject has {len(subject)} characters (max {MAX_SUBJECT_LENGTH})"
        )
    if not subject[:1].isupper():
        problems.append("subject is not capitalized")
    if subject.endswith("."):
        problems.append("subject ends with a period")
    if len(lines) < 3 or lines[1] != "":
        problems.append("no blank line between subject and body")
    long_lines = [
        number
        for number, line in enumerate(lines[2:], start=3)
        if len(line) > MAX_BODY_LINE_LENGTH
    ]
    if long_lines:
        problems.append(
            f"body lines over {MAX_BODY_LINE_LENGTH} characters: {long_lines}"
        )
    trailers = trailer_lines(lines)
    if trailers:
        names = ", ".join(line.split(":", 1)[0] for line in trailers)
        problems.append(f"trailers are not allowed: {names}")
    return problems


def main() -> int:
    """Comprueba el archivo indicado y devuelve el código de salida."""
    if len(sys.argv) != 2:
        print("usage: check_commit_message.py MESSAGE_FILE", file=sys.stderr)
        return 2
    try:
        message = Path(sys.argv[1]).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"cannot read {sys.argv[1]}: {error}; no verdict", file=sys.stderr)
        return 2
    subject = message.split("\n", 1)[0]
    problems = commit_message_problems(message)
    verdict = "OK" if not problems else "; ".join(problems)
    print(f"[{len(subject)}] {subject}: {verdict}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
