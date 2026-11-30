import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
from tools.requirements.requirements_sources import Sources, relation_rows, PROCESSES, CAPABILITIES
s = Sources(Path(sys.argv[1]))
for stem, p in ((PROCESSES, "P"), (CAPABILITIES, "C")):
    for k, v in sorted(relation_rows(s, stem, p).items()):
        print(k, " ".join(sorted(v)))
