# Objetivos de negocio

- **Responsabilidad:** registrar qué apuesta ehangor como negocio y cómo se sabrá si lo logró. Los objetivos están por encima de la jerarquía de requisitos ([base de conocimiento](#knowledge-base-foundations-requirements-hierarchy-4-objetivos-de-negocio-por-encima-de-la-jerarquia)).
- **Estado:** todos los objetivos son **candidatos**: se identificaron en esta instrucción a partir de documentos existentes y **requieren la aprobación del Responsable**. No se inventaron metas ni cifras: donde la fuente no da una medida, la medida figura como pendiente.
- **Fecha:** 2026-11-27 (instrucción ehangor 1.0.0, §23).

(business-business-objectives-1-catalogo)=

## 1. Catálogo

| Id | Objetivo candidato | Medida | Fuente | Estado |
|---|---|---|---|---|
| OBJ-01 | Que los usuarios obtengan contenidos multimedia de forma fiable y desatendida: el trabajo encolado no se pierde por cierres, fallos de red o restricciones de los sitios | Criterios de éxito de la visión: tras cerrar a mitad de una descarga, `run` continúa desde lo descargado; cancelar nunca deja procesos de ffmpeg o deno; una playlist grande no hace crecer la memoria con el número de entradas | [Visión, §1 y §7](../product/vision.md#7-criterios-de-éxito); [análisis, §1](../requirements/requirements-analysis.md#1-necesidad-61) | Candidato |
| OBJ-02 | Que un usuario sin experiencia técnica tenga el producto listo sin configurar herramientas a mano | Criterio de éxito de la visión: sin Python instalado, el entorno queda listo y verificado siguiendo solo el README; SUP-U03 (no más de cuatro comandos) | [Visión, §1 y §7](../product/vision.md#7-criterios-de-éxito) | Candidato. La obtención de ffmpeg con un comando adicional (ADR-0038) cuenta dentro de ese límite y debe comprobarse en Windows |
| OBJ-03 | Llegar a los usuarios de Windows primero y después a los de Android e iOS con un mismo producto | Pendiente: la fuente no fija una medida de alcance | [Modelo de negocio, §2 y §8](business-model-and-case.md#2-modelo-de-negocio); [visión, §2](../product/vision.md#2-posicionamiento) | Candidato; depende de D-27 (canales) |
| OBJ-04 | Sostener el producto con el modelo comercial aprobado (periodo inicial y modalidades en móviles) | Pendiente: el caso de negocio declara beneficios cualitativos y ningún importe | [Modelo de negocio, §3 y §8](business-model-and-case.md#8-caso-de-negocio) | Candidato; depende de D-25 y D-26 |
| OBJ-05 | Extender el valor del producto del obtener al procesar audio, video y texto (transcripción, traducción, subtítulos, voz) | Pendiente | [Hoja de ruta](../product/product-roadmap.md); [visión, §4](../product/vision.md#4-capacidades-del-producto) | Candidato; depende de D-28 |

## 2. Relación con la propuesta de valor y el modelo comercial

La **propuesta de valor** y el **modelo comercial** aprobados están en el [modelo de negocio](business-model-and-case.md) (§2 y §3). No se duplican aquí: los objetivos son las apuestas que esa propuesta y ese modelo persiguen.

| Objetivo | Elemento del modelo de negocio | Requisitos de negocio que lo aterrizan |
|---|---|---|
| OBJ-01 | Propuesta de valor: obtener y administrar resultados de forma persistente y recuperable | BReq-01, BReq-02 |
| OBJ-02 | Segmento: usuarios de Windows, incluidos equipos modestos | BReq-03 |
| OBJ-03 | Segmentos y canales | BReq-04 |
| OBJ-04 | Ingresos y costes | BReq-05 |
| OBJ-05 | Propuesta de valor, horizonte futuro | BReq-06 |

## 3. Aprobación pendiente

Ningún objetivo cambia el alcance aceptado ni autoriza trabajo. Al aprobarlos, el Responsable decide para cada uno: su enunciado, su medida y su horizonte de revisión. Hasta entonces, los requisitos de negocio que los aterrizan son también candidatos.
