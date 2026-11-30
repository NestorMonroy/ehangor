import re,sys,pathlib
root=pathlib.Path('/tmp/w140-plantuml/doc')
n=0
for p in sorted(root.rglob('*.rst')):
    lines=p.read_text().split('\n')
    i=0
    while i<len(lines):
        m=re.match(r'^(\s*)\.\. mermaid::',lines[i])
        if m:
            n+=1
            ind=len(m.group(1))
            j=i+1
            while j<len(lines) and (not lines[j].strip() or len(lines[j])-len(lines[j].lstrip())>ind):
                j+=1
            print(f"===== #{n} {p.relative_to(root)}:{i+1}-{j}")
            print('\n'.join(lines[i:j]))
            i=j
        else: i+=1
