import re,sys,pathlib
blocks=open('/tmp/plantuml-work/blocks.txt').read().split('===== #')[1:]
D='/tmp/w140-plantuml/doc/'
M={4:'architecture/diagrams/01-architecture-component-dependencies',5:'architecture/diagrams/01-architecture-entities-and-contracts',6:'architecture/diagrams/01-architecture-job-lifecycle',
7:'architecture/diagrams/02-flows-enqueue',8:'architecture/diagrams/02-flows-expansion',9:'architecture/diagrams/02-flows-download',10:'architecture/diagrams/02-flows-cancellation',11:'architecture/diagrams/02-flows-recovery-and-resume',12:'architecture/diagrams/02-flows-sqlite-model',
13:'architecture/diagrams/03-target-verified-dependency-graph',14:'architecture/diagrams/03-target-logical-view',15:'architecture/diagrams/03-target-current-execution-flow',16:'architecture/diagrams/03-target-capabilities',
17:'engineering/diagrams/validation-use-case-model-overview',18:'project-management/diagrams/iteration-plan-e3-unit-dependencies',19:'requirements/diagrams/requirements-analysis-fishbone',20:'requirements/diagrams/requirements-analysis-decision-relations',21:'requirements/diagrams/requirements-analysis-job-lifecycle',22:'requirements/diagrams/use-case-model-overview'}
for b in blocks:
    n=int(b.split()[0]);
    if n not in M: continue
    body=b.split('---\n',2)[-1]
    body='\n'.join(l for l in body.split('\n') if not re.match(r'\s*(classDef|class |cssClass)',l))
    p=open(D+M[n]+'.puml').read()
    pn=p.replace('\\n',' ')
    # labels
    labels=re.findall(r'\[\(?"([^"]+)"\)?\]|\(\["([^"]+)"\]\)|\[\("([^"]+)"\)\]|\{"([^"]+)"\}|"([^"]+)"',body)
    labels=[next(x for x in t if x) for t in labels]
    # message texts / transitions
    msgs=re.findall(r'(?:->>|-->>|-->|->|\|\|--o\{)[^:\n]*:\s*(.+)',body)
    edges=re.findall(r'^\s*(\w+)\s*(?:-->|-\.->|-\.\s*\w+\s*\.->|-\. "[^"]*" \.->|-- "[^"]*" -->|-->\|"[^"]*"\|)\s*(\w+)',body,re.M)
    pedges=set(re.findall(r'^\s*(\w+)\s*(?:-->|\.\.>|\.>|\|o--o\{|\|\|--o\{|->>|->|-->)\s*(\w+)',p,re.M))
    miss=[l for l in labels+msgs if l.strip().strip('"') not in pn]
    medges=[e for e in edges if e not in pedges]
    extra=len(pedges)-len(set(edges)) if edges else None
    print(f"#{n} {M[n].split('/')[-1]}: labels {len(labels)} msgs {len(msgs)} edges {len(set(edges))} puml_edges {len(pedges)} missing={miss[:6]} missing_edges={medges[:6]}")
