"""Compara el AST de guiones del árbol con el de su versión en un commit.

Uso, desde la raíz del repositorio:

    python3 -I check_ast_equivalence.py COMMIT RUTA...

Salidas: 0 si todos los AST coinciden (`ast.dump`); 1 si alguno difiere; 2 si
una ruta no existe en el commit o en el árbol. Los comentarios, la sangría y
la división de literales adyacentes no cambian el AST; cualquier cambio de
nombres, sentencias o valores sí.
"""

import ast
import subprocess
import sys
from pathlib import Path


def main() -> int:
    """Compara cada ruta y devuelve 0, 1 o 2."""
    commit, paths = sys.argv[1], sys.argv[2:]
    status = 0
    for path in paths:
        before = subprocess.run(
            ["git", "show", f"{commit}:{path}"], capture_output=True, check=False
        )
        if before.returncode != 0 or not Path(path).is_file():
            print(f"{path}: not found")
            return 2
        same = ast.dump(ast.parse(before.stdout)) == ast.dump(
            ast.parse(Path(path).read_bytes())
        )
        print(f"{path}: {'AST equal' if same else 'AST DIFFERS'} to {commit}")
        status = status or (0 if same else 1)
    return status


if __name__ == "__main__":
    sys.exit(main())
