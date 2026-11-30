# Distinciones de §52 y límites de §106

Base: `doc/analysis/actors.rst` y `doc/analysis/system-context.rst` en `c882fdf`;
`doc/requirements/use-case-model.rst`, §1 (actores); gobierno, §2; coordinación
de agentes, §4; ADR-0023 (citado por el gobierno: roles como responsabilidades).

## 1. Comprobado

| Hecho | Evidencia |
|---|---|
| Actores del producto: User, Programa cliente, Media site, Mantenedor, Sistema de archivos, Servicio de SponsorBlock, Temporizador | `use-case-model.rst`, §1 (filas en negrita) |
| Ningún caso de uso tiene un agente de IA como actor | `grep -i agente` en `use-case-model.rst` y `use-cases/`: única coincidencia «agente de usuario» (UC-20 A7, cabecera HTTP) |
| `actors.rst` §2 llamaba «actores» a Responsable, Evaluador y Agente de implementación | `actors.rst`, líneas 72–92 (c882fdf) |
| El contexto sitúa los componentes de extracción y conversión **fuera** del sistema como dependencias | `system-context.rst`, §1 y fila «Componentes de extracción y conversión multimedia» |
| UC-25 A7 (abrir un resultado con otra aplicación) está aceptado y ausente | `uc-25-*.rst`, línea 57 |
| La importación figuraba «sin necesidad registrada» en contexto §4 y §8 y procesos §7 | Esas líneas en c882fdf; 1.4.3, §2 la incluye en la dirección |

## 2. Contradicciones resueltas

1. **Agente de implementación como actor** (actores, §2): según §52 es la
   denominación del gobierno para quien ejecuta roles delegados; lo desempeñan
   instancias de agente con Agent Roles. Solo el Evaluador es actor, y del
   sistema de validación. Disposición: `CONFLICT` resuelto en la autoridad.
2. **Primer borrador propio** (descartado antes del commit): decía que una
   biblioteca integrada queda «dentro de la frontera»; contradecía el contexto,
   §1. Corregido: es componente externo (dependencia), no actor.

## 3. Aplicado

- `actors.rst`: `:Estado:`; §2 reescrito como «Participantes del proceso de
  desarrollo y validación» con columna «Noción»; §3.1 nuevo (ocho nociones en
  el modelo del producto y en el del desarrollo); §5, dos hallazgos
  (bibliotecas integradas; agentes).
- `system-context.rst`: `:Estado:`; §1, párrafo «Fuera del contexto del
  producto (modelo del desarrollo)»; §3, fila «Aplicaciones del Usuario»;
  §4 y §8, importación como dirección declarada sin necesidad; §8, hallazgo
  sobre bibliotecas y agentes. El diagrama de contexto no cambia (la fila nueva
  es un sistema externo del equipo; añadirla al diagrama es opcional y
  quedaría como propuesta).

## 4. Propuestas (fuera de alcance)

En `proposals.md`: descripción del actor User sin interfaz (ya propuesta en la
1.4.0, se reitera); no modelar como actor la aplicación de UC-25 A7; decidir si
el diagrama de contexto muestra «Aplicaciones del Usuario».
