"""Clasifica los directorios de /tmp no tratados artefacto por artefacto (herramienta de la recuperación)."""
import csv, json, os, re, subprocess
COVERED = {"exp142","exp141-playback","ref141","ref142","ctx140","ctx141","ctx142","obl142","audit141-scripts","scripts141inf","ev130","recovery-tools"}
SYSTEM = re.compile(r"^(claude-0|claude-tool-results|tmp.*|pytest-of-root|hsperfdata_root|node-compile-cache|v8-compile-cache-0|__pycache__|uvt|cc-socks|initgoogle_syslog_dir\.0|runtime-root|lu4915br6d\.tmp)$")
VENV = re.compile(r"(^venv|venv$|-venv-|^\.venv)")
BUILD = re.compile(r"(^build|^b1\d\d$|html|^sphinx-|^sph-|^sphx-|^corr-sphinx$|png$|^outputs$)")
THIRD_DOCS = {"babok","pmbok8","uml24-src","GreenTuber-example"}
rows=[]
for line in open("/tmp/recovery-tools/tmpdirs.tsv"):
    d,g=line.rstrip("\n").split("\t")
    if d in COVERED or d.startswith("w143-"): continue
    p="/tmp/"+d
    try:
        out=subprocess.run(["du","-sb",p],capture_output=True,text=True,timeout=60).stdout.split()
        size=int(out[0]) if out else None
    except Exception: size=None
    remote=g[4:] if g.startswith("git:") else ""
    if SYSTEM.match(d): disp,just="DISCARDED","Temporal del sistema o de herramientas"
    elif VENV.search(d): disp,just="DISCARDED","Entorno virtual reconstruible"
    elif d in THIRD_DOCS: disp,just="DISCARDED","Material de terceros aportado por el Responsable; no se versiona"
    elif remote and "/tmp/ehangor" in remote or d.startswith("ehangor"): disp,just="DISCARDED","Copia del repositorio ehangor (clon o árbol de trabajo); su contenido es el de la historia Git"
    elif remote and not re.search(r"github.com/(NestorMonroy|jcg-admin)/",remote): disp,just="DISCARDED",f"Clon de un repositorio de terceros ({remote}); su identidad, si se usó como referencia, está en el inventario de referencias"
    elif remote: disp,just="DISCARDED",f"Clon de un repositorio propio con remoto {remote}; fuera del alcance de esta recuperación"
    elif BUILD.search(d): disp,just="DISCARDED","Construcción o salida generada, reconstruible"
    else: disp,just="DEFERRED","Directorio de trabajo de instrucciones anteriores no examinado artefacto por artefacto en esta actividad"
    rows.append(dict(activity="(sin actividad)",identity=d,origin=p,sha256="-",registered="-",verification=f"Inspeccionado (nombre, remoto; {size if size is not None else '?'} bytes)",disposition=disp,destination="-",justification=just))
json.dump(rows,open("/tmp/recovery-tools/rows/_tmpdirs.json","w"),ensure_ascii=False,indent=1)
from collections import Counter; print(Counter(r["disposition"] for r in rows)); print(len(rows))
print([r["identity"] for r in rows if r["disposition"]=="DEFERRED"])
