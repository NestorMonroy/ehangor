import sys,re
from bs4 import BeautifulSoup
src,needle,out=sys.argv[1],sys.argv[2],sys.argv[3]
s=BeautifulSoup(open(src,encoding='utf-8').read(),'lxml')
a=s.find('article',attrs={'role':'main'})
el=a.find(string=re.compile(re.escape(needle)))
blk=el.find_parent(['p','tr','li','dd','table'])
tbl=el.find_parent('table')
target=tbl if (tbl and len(sys.argv)>4) else blk
a.clear(); a.append(target)
open(out,'w',encoding='utf-8').write(str(s))
