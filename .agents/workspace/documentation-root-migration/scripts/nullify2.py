import re, subprocess, sys, os
os.chdir(sys.argv[1]); env = os.environ | {"UV_PROJECT_ENVIRONMENT": "/tmp/venv130-rsttools"}
CASES = [
 ("N19 exclusión de _build", "tools/documentation/check_report_identity.py", ', "_build/**")', ",)", "tests/tools/documentation/test_check_report_identity.py"),
]
def run(t):
    r = subprocess.run(["uv","run","-q","pytest","-q","-p","no:cacheprovider",t], capture_output=True, text=True, env=env)
    f = re.search(r"(\d+) failed", r.stdout); p = re.search(r"(\d+) passed", r.stdout)
    return (int(f.group(1)) if f else 0, int(p.group(1)) if p else 0)
for name, path, old, new, t in CASES:
    text = open(path).read(); assert text.count(old) == 1
    b = run(t); open(path,"w").write(text.replace(old,new))
    try: n = run(t)
    finally: subprocess.run(["git","checkout","--",path], check=True)
    a = run(t)
    print(f"{name}: antes {b[0]} fallos/{b[1]} ok; anulado {n[0]} fallos; restaurado {a[0]} fallos/{a[1]} ok")
