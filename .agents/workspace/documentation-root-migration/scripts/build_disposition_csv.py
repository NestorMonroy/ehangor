import csv, re, subprocess, sys
from pathlib import Path
repo=Path('/tmp/ehangor'); root='docs/source'
files=sorted(set(subprocess.run(['git','-C',str(repo),'ls-files','--cached','--others','--exclude-standard','--',root],capture_output=True,text=True,check=True).stdout.split()))
pop=[f.removeprefix(root+'/') for f in files]
verified=set(re.findall(r'^[A-Z_]+ = Path\("([a-z][^"]+\.md|requirements/use-cases)"\)',(repo/'tools/requirements/check_requirements_model.py').read_text()+(repo/'tools/governance/check_compliance.py').read_text(),re.M))
def clean(s,limit=160):
    s=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',s).replace('|','/').replace('*','').strip()
    if len(s)>limit:
        cut=s[:limit]; s=cut[:cut.rfind(' ')]+' …'
    return s[:1].upper()+s[1:]
def header(path,key):
    if not path.endswith('.md'): return ''
    for line in (repo/root/path).read_text('utf-8').splitlines()[:15]:
        m=re.match(r'- \*\*'+key+r':\*\*\s*(.*)',line)
        if m: return m.group(1)
    return ''
def title(path):
    if not path.endswith('.md'): return ''
    for line in (repo/root/path).read_text('utf-8').splitlines():
        if line.startswith('# '): return line[2:]
    return path
rows=[]
for p in pop:
    name=p.rsplit('/',1)[-1]; ref=p.startswith('knowledge-base/references/')
    resp=header(p,'Responsabilidad') or ('Material de terceros: '+title(p) if ref else '')
    if not resp:
        if p=='conf.py': resp='Configuración de Sphinx'
        elif p.endswith('.json') or p.endswith('.txt'): resp='Resultados en bruto de un experimento'
        elif p.endswith('.csv'): resp='Datos de la tabla generada de su documento'
        elif name=='index.md': resp='Índice de '+ (p.rsplit('/',1)[0] if '/' in p else 'la documentación')
        else: resp=title(p)
    st=header(p,'Estado')
    st=clean(re.split(r'(?<=[a-z\)])\. ',st)[0],90) if st else ('Material de terceros' if ref else 'No declarado en la cabecera')
    if ref: auth='Material de terceros'
    elif p.startswith('project-management/succession/') and name!='index.md': auth='Registro histórico'
    elif p.startswith('quality/experiments/') and name!='index.md': auth='Evidencia'
    elif name=='index.md': auth='Índice'
    elif p=='conf.py': auth='Configuración'
    elif p.endswith('.csv'): auth='Datos de una tabla generada'
    else: auth='Canónica'
    disp='MOVE'; target='doc/'+p; risks=''; tests='Construcción con `-W`; enlaces del verificador'
    just='Misma responsabilidad; cambio de raíz (paso 2 del §16); conversión a RST en el paso 3'
    if ref:
        just='Material de terceros: se mueve sin convertir (§2)'; tests='Construcción con `-W`'
    elif auth=='Evidencia':
        just='Evidencia: se mueve con su documento y no se edita'
        if not p.endswith('.md'): tests='Enlaces desde su documento resueltos'
    elif auth=='Registro histórico':
        just='Registro histórico: se mueve sin cambiar su contenido'
    if p=='conf.py':
        disp='UPDATE'; target='doc/conf.py'; just='`parents[2]` pasa a `parents[1]`; sufijo `.rst`; excluir `_build`'; risks='Rompe la construcción si la profundidad no se ajusta'; tests='`test_documentation_build.py` y construcción con `-W`'
    elif name=='index.md':
        disp='UPDATE'; target='doc/'+p[:-3]+'.rst'; just='Navegación por necesidad del lector (§13), en el paso 5'; risks='Documentos huérfanos'; tests='Construcción con `-W`: 0 huérfanos'
    elif p=='architecture/00-vocabulary.md':
        disp='RENAME'; target='doc/glossary.rst'; just='Diccionario canónico convertido en el glosario con la directiva `glossary` (§12)'; risks='Muchas referencias entrantes; definiciones duplicadas si conviven'; tests='Todos los términos presentes; `:term:` sin avisos'
    elif p=='project-management/succession/final-report.md':
        disp='DEFER'; target=''; just='El nombre no dice de qué ejecución es; renombrarlo es una retirada de nombre (paso 6 del §16)'; risks='Referencias entrantes'; tests='Enlaces actualizados'
    elif p in ('engineering/development-case.md','engineering/documentation-strategy.md'):
        disp='DEFER'; target=''; just='Normativa candidata a `standards/`; se decide en la reconciliación semántica (§9)'; risks='Doble autoridad si se copia'; tests='Construcción con `-W`; enlaces del verificador'
    if p in verified:
        risks=(risks+'; ' if risks else '')+'Ruta fija en el verificador'
        tests='Mismas poblaciones y tablas generadas del verificador antes y después'
    if p.startswith('requirements/use-cases/'):
        risks='El verificador lee el directorio y su patrón de nombre'; tests='Mismas poblaciones del verificador antes y después'
    rows.append(dict(path=p,responsibility=clean(resp),authority=auth,state=st,disposition=disp,target=target,justification=just,risks=risks,tests=tests))
out=repo/root/'engineering/document-disposition.csv'
with out.open('w',encoding='utf-8',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print(len(rows), 'missing', [p for p in pop if p not in {r['path'] for r in rows}])
