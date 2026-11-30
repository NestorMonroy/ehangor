import json,sys,re
HEX=re.compile(r'^[0-9a-f]{64}$')
out=[]
def walk(o,p,f):
    if isinstance(o,dict):
        # dict with sha256-like keys
        for k,v in o.items():
            if isinstance(v,str) and HEX.match(v):
                ident=o.get('path') or o.get('file') or o.get('name') or o.get('location') or ''
                out.append((f,p+'.'+k,ident,v))
            else:
                walk(v,p+'.'+k,f)
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,p+'[%d]'%i,f)
    elif isinstance(o,str):
        for m in re.finditer(r'(/tmp/\S+?)[^\w./-].{0,40}?([0-9a-f]{64})',o):
            out.append((f,p+'(text)',m.group(1),m.group(2)))
for f in sys.argv[1:]:
    walk(json.load(open(f)),'',f.split('/')[-1])
skip=re.compile(r'runs\[\d+\]\.(model_files|repetitions_raw)|text_sha256|transcript')
for r in out:
    if skip.search(r[1]): continue
    print('\t'.join(r))
