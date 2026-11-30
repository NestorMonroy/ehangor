import re,sys
src=open(sys.argv[1],encoding='utf-8',errors='replace').read()
auth=open(sys.argv[2],encoding='utf-8').read()
pat=sys.argv[3]
ids=sorted(set(re.findall(pat,src)))
miss=[i for i in ids if i not in auth]
print(sys.argv[1], 'ids',len(ids),'missing',len(miss), miss[:10])
