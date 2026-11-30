import json,sys
r=json.load(open(sys.argv[1]))
def flat(bl):
  out=[];i=0
  while i<len(bl):
    k,t=bl[i]
    if k=='dt':
      if i+1<len(bl) and bl[i+1][0]=='p':
        out.append(('p',(t+' '+bl[i+1][1]).strip())); i+=2; continue
      out.append(('p',t)); i+=1; continue
    out.append((k,t)); i+=1
  return out
cnt={'field':0,'endash':0,'emptycell':0,'rest':0}
for d,v in r.items():
  for x in v['text_diffs']:
    b=[tuple(y) for y in x['before']]; a=flat([tuple(y) for y in x['after']])
    if b==a: cnt['field']+=1; continue
    if b==[(k,t.replace('–','--')) for k,t in a]: cnt['endash']+=1; print('ENDASH',d,a[0][1][:60]); continue
    if all(t=='' for _,t in b) and all(t=='' for _,t in a) and len(a)==len(b): cnt['emptycell']+=1; continue
    cnt['rest']+=1; print('REST',d,json.dumps(b,ensure_ascii=False)[:500],'\n   ',json.dumps(a,ensure_ascii=False)[:500])
print(cnt)
