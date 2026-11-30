import sys, json, re, subprocess
rev = sys.argv[1]
ls = subprocess.run(['git','-C','/tmp/thyrox','ls-tree','-r',rev,'--','.claude/workbench'],capture_output=True,text=True,check=True).stdout
items=[]
for line in ls.splitlines():
    meta,p=line.split('\t',1)
    if re.fullmatch(r'\.claude/workbench/[^/]+/manifest\.jsonl',p): items.append((meta.split()[2],p))
inp=''.join(h+'\n' for h,_ in items).encode()
out=subprocess.run(['git','-C','/tmp/thyrox','cat-file','--batch'],input=inp,capture_output=True,check=True).stdout
pos=0; req=('question','instrument','metric','blind_to','destination')
stats={'manifests':0,'parse_error':0,'empty':0,'all_keys':0,'missing_some':0}
missing_count={k:0 for k in req}
for h,p in items:
    nl=out.index(b'\n',pos); hdr=out[pos:nl].split(); n=int(hdr[2]); body=out[nl+1:nl+1+n]; pos=nl+1+n+1
    stats['manifests']+=1
    try:
        merged={}
        for l in body.decode('utf-8').splitlines():
            if l.strip(): r=json.loads(l); r.pop('kind',None); merged.update(r)
    except Exception: stats['parse_error']+=1; continue
    if not merged: stats['empty']+=1
    miss=[k for k in req if not merged.get(k)]
    for k in miss: missing_count[k]+=1
    stats['all_keys' if not miss else 'missing_some']+=1
print(stats, missing_count)
