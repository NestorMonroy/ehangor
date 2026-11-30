import re,pathlib
D=pathlib.Path('/tmp/w140-plantuml/doc')
F={4:('architecture/01-architecture.rst','01-architecture-component-dependencies','Componentes de ehangor y sus dependencias permitidas','Componentes y dependencias permitidas'),
5:('architecture/01-architecture.rst','01-architecture-entities-and-contracts','Entidad Job, objetos de valor, enumeraciones y contratos por componente','Entidades y contratos'),
6:('architecture/01-architecture.rst','01-architecture-job-lifecycle','Máquina de estados de un job','Ciclo de vida de un job'),
7:('architecture/02-flows-persistence-and-operations.rst','02-flows-enqueue','Secuencia de enqueue: CommandLine, EnqueueMedia y JobStore','Secuencia: encolar'),
8:('architecture/02-flows-persistence-and-operations.rst','02-flows-expansion','Secuencia de la expansión de un job','Secuencia: expansión'),
9:('architecture/02-flows-persistence-and-operations.rst','02-flows-download','Secuencia de la descarga de un job','Secuencia: descarga'),
10:('architecture/02-flows-persistence-and-operations.rst','02-flows-cancellation','Secuencia de la cancelación cooperativa y forzada','Secuencia: cancelación'),
11:('architecture/02-flows-persistence-and-operations.rst','02-flows-recovery-and-resume','Secuencia de la recuperación y la reanudación','Secuencia: recuperación y reanudación'),
12:('architecture/02-flows-persistence-and-operations.rst','02-flows-sqlite-model','Tablas jobs y job_requests y sus relaciones','Modelo del esquema SQLite'),
13:('architecture/03-target-architecture-and-evolution.rst','03-target-verified-dependency-graph','Imports directos entre componentes, sin ciclos','Grafo de dependencias verificado'),
14:('architecture/03-target-architecture-and-evolution.rst','03-target-logical-view','Componentes existentes y propuestos de la arquitectura objetivo','Vista lógica y de componentes'),
15:('architecture/03-target-architecture-and-evolution.rst','03-target-current-execution-flow','Procesos, almacén SQLite y mensajes entre la coordinación y los workers','Flujo vigente reconstruido desde el código'),
16:('architecture/03-target-architecture-and-evolution.rst','03-target-capabilities','Capacidades agrupadas: interfaces, contratos públicos, núcleo, mecanismos de ejecución y acceso comercial','Capacidades'),
17:('engineering/validation-use-case-model.rst','validation-use-case-model-overview','Casos de uso de la herramienta de validación y sus actores','Casos de uso de la validación'),
18:('project-management/iteration-plan-e3.rst','iteration-plan-e3-unit-dependencies','Dependencias entre las unidades U1 a U16 de E3','Dependencias entre unidades (A → B: B depende de A)'),
19:('requirements/requirements-analysis.rst','requirements-analysis-fishbone','Espina de pescado: categorías de causas y su efecto','Espina de pescado'),
20:('requirements/requirements-analysis.rst','requirements-analysis-decision-relations','Relaciones de dependencia entre las decisiones D-1 a D-21','Relación entre decisiones (A → B: B depende de A)'),
21:('requirements/requirements-analysis.rst','requirements-analysis-job-lifecycle','Estados de un job y sus transiciones, con elegibilidad y condiciones','Ciclo de vida del job'),
22:('requirements/use-case-model.rst','use-case-model-overview','Casos de uso aceptados de ehangor y sus actores','Casos de uso aceptados'),
}
blocks=open('/tmp/plantuml-work/blocks.txt').read().split('===== #')[1:]
ranges={}
for b in blocks:
    h=b.split('\n')[0]; n=int(h.split()[0]); s,e=map(int,h.split(':')[-1].split('-')); ranges[n]=(s,e)
byfile={}
for n,(f,*_) in F.items(): byfile.setdefault(f,[]).append(n)
for f,ns in byfile.items():
    p=D/f; lines=p.read_text().split('\n')
    for n in sorted(ns,key=lambda n:-ranges[n][0]):
        s,e=ranges[n]; _,name,alt,cap=F[n]
        assert lines[s-1].startswith('.. mermaid::'),(f,s)
        # drop trailing blank lines inside range
        new=[f'.. figure:: diagrams/{name}.svg',f'   :alt: {alt}','',f'   {cap} (fuente: ``diagrams/{name}.puml``).']
        seg=lines[s-1:e]
        trail=0
        while seg and not seg[-1].strip(): seg.pop(); trail+=1
        lines[s-1:e]=new+['']*trail
    p.write_text('\n'.join(lines))
    print(f,len(ns))
