import sys, re, collections
path = sys.argv[1]
runs = collections.defaultdict(list); size = collections.Counter()
for line in open(path, encoding='utf-8', errors='replace'):
    meta, p = line.rstrip('\n').split('\t', 1)
    parts = meta.split(); sz = parts[3]
    p = p.strip('"')
    rel = p[len('.claude/workbench/'):]
    if '/' not in rel: continue
    run, rest = rel.split('/', 1)
    runs[run].append(rest)
    size[run] += int(sz) if sz.isdigit() else 0
iso = re.compile(r'-\d{8}T\d{6}$')
c = collections.Counter()
for run, files in runs.items():
    top = {f.split('/')[0] for f in files}
    c['runs'] += 1
    c['iso_suffix'] += bool(iso.search(run))
    for k in ['manifest.jsonl','manifest.json','README.md','DIRECTIVE.md','RECORD.md','probes','outputs','tests','scripts','references']:
        c['has_'+k] += k in top
    c['no_manifest'] += not ({'manifest.jsonl','manifest.json'} & top)
tot = sum(size.values())
print(dict(c)); print('total_bytes', tot, 'files', sum(len(v) for v in runs.values()))
for run, s in size.most_common(5): print(' big', run, s, len(runs[run]))
fc = sorted(len(v) for v in runs.values()); print('files/run median', fc[len(fc)//2], 'max', fc[-1])
slugs = collections.Counter(iso.sub('', r) for r in runs); rep = {k:v for k,v in slugs.items() if v>1}
print('slugs with >1 run', len(rep), 'runs in them', sum(rep.values()))
