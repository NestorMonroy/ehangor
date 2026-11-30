import json, sys, urllib.request
cat = json.load(open('/tmp/VoiceBlueprintPro/mobile/contract/models.json'))
out = {}
for m in cat['models']:
    url = f"https://huggingface.co/api/models/{m['repo']}/revision/{m['revision']}?blobs=true"
    try:
        info = json.load(urllib.request.urlopen(url, timeout=60))
    except Exception as e:
        print(m['id'], 'ERR', e); continue
    sib = {s['rfilename']: s for s in info.get('siblings', [])}
    ok = 0; bad = []
    for f in m['files']:
        if f.get('url') or f.get('bundled'):
            continue
        s = sib.get(f['path'])
        if not s:
            bad.append((f['path'], 'missing')); continue
        size = s.get('size'); sha = (s.get('lfs') or {}).get('sha256')
        if size != f['size'] or (sha and sha != f['sha256']):
            bad.append((f['path'], size, f['size'], sha and sha[:12], f['sha256'][:12]))
        else:
            ok += 1
    card = info.get('cardData') or {}
    print(m['id'], '| sha', info.get('sha'), '| ok', ok, '| bad', bad, '| card license', card.get('license'), card.get('license_name'), '| tags-license', [t for t in info.get('tags', []) if t.startswith('license:')], '| gated', info.get('gated'))
