"""Fracción de líneas no vacías de un borrador presentes literalmente en alguna autoridad dada."""
import sys
src=[l for l in open(sys.argv[1],encoding='utf-8',errors='replace').read().splitlines() if l.strip()]
auth='\n'.join(open(p,encoding='utf-8').read() for p in sys.argv[2:])
n=sum(1 for l in src if l in auth)
print(f"{sys.argv[1]}\t{n}/{len(src)}")
