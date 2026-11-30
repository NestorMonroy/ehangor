import re, sys
def rows(path, start="<!-- compliance-obligations:start -->", end="<!-- compliance-obligations:end -->"):
    t=open(path,encoding='utf-8').read().split(start,1)[1].split(end,1)[0]
    out=[[c.strip() for c in l.strip().strip('|').split('|')] for l in t.splitlines() if l.startswith('| I')]
    return [r for r in out if re.match(r'I\d{3}-',r[0])]
old={r[0]:r[5].strip('`') for r in rows(sys.argv[1])}
new=rows(sys.argv[2])
corr=rows(sys.argv[2],"### 4.1 ","\n## 5. ")
newst={}
for r in new:
    base=re.match(r'(I\d{3}-\d+)',r[0])[1]
    newst.setdefault(base,[]).append((r[0],r[5].strip('`')))
ctreat={c[0]:(c[3],c[4]) for c in corr}
print('rows with multiple provenances:',sum(1 for r in new if 'reiterada' in r[1] or 'criterio en' in r[1]))
n=0
for k,s in old.items():
    ns=newst.get(k)
    if ns and len(ns)==1 and ns[0][1]==s: continue
    n+=1
    if ns: print(k,s,"->",", ".join(f"{a} {b}" for a,b in ns))
    else: print(k,s,"-> sin fila:",ctreat[k][0],"=>",ctreat[k][1][:70])
print("changed:",n)
