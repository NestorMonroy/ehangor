# Diseño — Parte 0: vocabulario del proyecto

- **Estado:** Borrador para revisión
- **Fecha:** 2026-11-22
- **Base:** [principios de nombres](../../reference/naming-principles/clean-code-naming-principles.md) y [guías de clean code](../../reference/clean-code-guidelines/clean-code-guidelines/practise/naming.md)

Este documento fija **una palabra por concepto** (principio #8). Todo identificador del código y todo término del diseño debe salir de aquí. Si hace falta un concepto nuevo, se añade aquí antes de usarlo.

---

## 1. Conceptos del dominio

| Palabra | Significa | No usar |
|---|---|---|
| **job** | Unidad de trabajo de la cola: expandir una URL o descargar un contenido | task, item, entry (como sinónimo de job) |
| **job kind** | Tipo de job: `EXPANSION` o `DOWNLOAD` | type, mode |
| **job status** | Estado del ciclo de vida de un job | state, phase |
| **expansion** | Resolver una URL para descubrir qué contenidos contiene | resolve, flatten, unpack |
| **playlist** | Colección de contenidos que produce varios jobs hijos | list, collection |
| **playlist entry** | Elemento descubierto al expandir una playlist, antes de ser job | item, child (antes de crearse el job) |
| **media** | Contenido descargable (video o audio) | video (salvo que sea solo video), file |
| **media key** | Identidad de un contenido: extractor + identificador | id (a secas), archive id |
| **download options** | Opciones con las que se descarga un contenido | options (a secas), settings, config |
| **format selector** | Expresión de yt-dlp que elige formatos (`bv*+ba/b`) | format (a secas), quality |
| **selected format** | Formato concreto que yt-dlp eligió para un job | chosen format, format code |
| **failure reason** | Clasificación de dominio de un fallo | error type, error code |

## 2. Conceptos de ejecución

| Palabra | Significa | No usar |
|---|---|---|
| **worker** | Proceso (o hilo, en el prototipo) que ejecuta jobs | executor, runner, slave |
| **worker pool** | Conjunto fijo de workers | executor pool, cluster |
| **worker event** | Mensaje de un worker hacia el proceso principal sobre un job | notification, callback, signal |
| **worker instruction** | Mensaje del proceso principal hacia un worker (`RunJob`, `CancelJob`, `ShutDown`) | command, task, order |
| **job request** | Petición de un usuario sobre un job existente (`CANCEL`, `RETRY`), guardada para el proceso de la cola | command, action |
| **cancel** | Intención sobre un **job**: que deje de ejecutarse | abort, stop, kill (para jobs) |
| **terminate** | Acción sobre **procesos** del sistema operativo | kill, cancel (para procesos) |
| **process tree** | Un worker y todos los procesos que crea (ffmpeg, deno) | process group, job object (en nombres propios) |
| **publish** | Enviar un worker event | emit, send, notify |
| **recover** | Corregir jobs interrumpidos por un cierre inesperado | resume (reservado para continuar una descarga) |
| **resume** | Continuar una descarga parcial desde los archivos `.part` | recover, restart |

## 3. Verbos de acceso a datos

Siguiendo la guía de verbos por concepto (`create`, `get`, `update`):

| Verbo | Uso | No usar |
|---|---|---|
| `create` | Guardar algo nuevo | add, insert, save (para nuevo) |
| `get` | Leer sin modificar | fetch, retrieve, find, load |
| `update` | Modificar algo existente | save, edit, modify, set |
| `delete` | Eliminar | remove, purge (en código; `purge` sí como comando de la CLI) |
| `has_` / `is_` | Consultas booleanas, siempre en positivo | `not_exists`, `is_missing` |

## 4. Reglas de forma

- **Sin codificaciones** (#6): nada de prefijos `ix_`, `ux_`, `I` en interfaces, ni sufijos de tipo como `_json`, `_list`, `_dict`.
- **Sin palabras de ruido** (#3): `data`, `info`, `manager`, `helper`, `util`, `stuff`, `object` no aparecen en nombres propios. Excepción: `info_dict` cuando se refiere literalmente al objeto de yt-dlp, y solo dentro de `media_extraction/`.
- **Sin nombres de patrón cuando no aportan intención** (#9): `JobStore` y no `JobRepository`; `MediaSource` y no `MediaGateway`.
- **Sin argumentos booleanos que cambien el comportamiento**: si un flag elige entre dos acciones, son dos funciones (`request_cancellation` y `terminate_worker_running`).
- **Booleanos en positivo**: `has_active_download`, no `is_not_downloaded`.
- **Pronunciables** (#4): `YT_DLP_GUI_CLONE_` como prefijo de variables de entorno, no `YTDLPGC_`.
- **Longitud según el alcance** (#5): nombres cortos solo en ámbitos muy pequeños (un índice de bucle); nombres completos en todo lo público.

## 5. Términos de terceros

Se conservan los nombres propios de herramientas externas cuando se habla de ellas, pero no se trasladan a nuestros nombres:

| Término externo | Dónde puede aparecer | Nuestro término |
|---|---|---|
| `info_dict`, `outtmpl`, `extract_flat` | Solo dentro de `media_extraction/` | playlist entry, output template, expansion |
| `download_archive` | No se usa ([ADR-0012](../notes/adr-0012-no-download-archive-no-database-triggers.md)) | media key en la base de datos |
| *Job Object* de Windows | Solo dentro de la implementación para Windows | process tree |
