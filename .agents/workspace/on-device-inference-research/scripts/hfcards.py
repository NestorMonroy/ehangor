import json, sys, urllib.request
repos = sys.argv[1:]
for r in repos:
    try:
        i = json.load(urllib.request.urlopen(f"https://huggingface.co/api/models/{r}?blobs=true", timeout=60))
    except Exception as e:
        print(r, 'ERR', e); continue
    card = i.get('cardData') or {}
    st = (i.get('safetensors') or {})
    sib = i.get('siblings', [])
    big = sorted([(s.get('size') or 0, s['rfilename']) for s in sib], reverse=True)[:4]
    print(f"{r} | sha {i.get('sha')} | modified {i.get('lastModified','')[:10]} | lic {card.get('license')} {card.get('license_name','') or ''} | gated {i.get('gated')} | params {st.get('total')} {st.get('parameters')} | base {card.get('base_model')} | big {[(round(a/1e6,1),b) for a,b in big]}")
