import shutil, subprocess, filecmp, os
M="tools/governance/compliance_noncompliance.py"
shutil.copy(M, "/tmp/obl130/null/orig.py")
src=open(M).read()
patches={
 "R23 registro de cada NONCOMPLIANT": ('if state == NONCOMPLIANT and identifier not in counts', 'if False'),
 "R24 vocabulario de resolución": ('if resolution not in RESOLUTIONS:', 'if False:'),
 "R25 «Abierto» solo con NONCOMPLIANT": ('if resolution == OPEN and state != NONCOMPLIANT:', 'if False:'),
 "R26 «Resuelto» con prevención y verificación": ('if resolution == RESOLVED and (', 'if False and ('),
 "R27 aplicabilidad actual": ('if record[CURRENT] in NO_VALUE:', 'if False:'),
 "R28 estado resultante": ('if resulting_state(record[RESULTING]) != state:', 'if False:'),
 "R29 obligación inexistente": ('if state is None:\n        return [', 'if False:\n        return ['),
 "R30 registro duplicado": ('if count > 1', 'if False'),
}
env=dict(os.environ)
for name,(old,new) in patches.items():
    assert src.count(old)==1,(name,src.count(old))
    open(M,"w").write(src.replace(old,new))
    r=subprocess.run(["uv","run","pytest","-q","-p","no:cacheprovider","tests/tools/governance"],capture_output=True,text=True,env=env)
    last=[l for l in r.stdout.splitlines() if " passed" in l or " failed" in l][-1]
    shutil.copy("/tmp/obl130/null/orig.py", M)
    print(f"{name}: rc={r.returncode} :: {last}")
r=subprocess.run(["uv","run","pytest","-q","-p","no:cacheprovider","tests/tools/governance"],capture_output=True,text=True,env=env)
print("restored:", [l for l in r.stdout.splitlines() if " passed" in l][-1], "identical:", filecmp.cmp(M,"/tmp/obl130/null/orig.py",shallow=False))
