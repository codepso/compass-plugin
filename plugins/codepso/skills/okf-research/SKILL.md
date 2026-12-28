---
name: okf-research
description: >-
  Codepso Compass: Investigar un tema y guardar los hallazgos en docs/research o en el research/ de un change, antes o durante su planificación.
  Usar cuando se pida investigar, explorar o comparar algo y conservar lo aprendido. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No planifica el change: eso lo hace sdd-start.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Investigar un tema

## Antes de empezar

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Entradas: qué investigar y el proyecto donde se guardará. Si falta lo primero, pregunta «¿Qué quieres investigar?»; si el proyecto es ambiguo, pregunta cuál es. Espera la respuesta.

Lee las instrucciones aplicables del proyecto, `docs/rules.md` si existe y las [reglas compartidas de OKF](../../knowledge/okf/rules.md). No se requiere la base documental.

## Pasos

1. Elige la carpeta según [Destino](#destino) y revisa si ya hay investigación del mismo tema; si la hay, amplíala.
2. Propón el nombre de la carpeta del tema según [Nombre de la carpeta](../../knowledge/framework/rules.md#nombre-de-la-carpeta) y los documentos que crearás. Espera la aprobación según la [regla de aprobación](../../knowledge/okf/rules.md#aprobación-de-cambios-en-archivos). Cumple también [Documentación existente](../../knowledge/okf/rules.md#documentación-existente).
3. Investiga las fuentes pertinentes y registra lo que indica [Research](../../knowledge/okf/rules.md#research).
4. Aplica [Escenarios y recomendaciones](#escenarios-y-recomendaciones).
5. Guarda los hallazgos y actualiza el `index.md` del tema y los de las carpetas superiores hasta `docs/`, creando los que falten.

## Destino

Cada tema tiene su carpeta, con un `index.md` y los documentos `.md` que necesite, sin una estructura fija.

| Pregunta investigada | Carpeta |
| --- | --- |
| Afecta al proyecto como conjunto, a varios changes o todavía no tiene un change dueño. | `<project>/docs/research/<tema>/` |
| Trata de una feature que ya tiene un change dueño o se está delimitando como tal. | `<project>/docs/changes/<change>/research/<tema>/` |
| Trata de una organización o workspace, sin un proyecto particular como dueño. | `docs/research/<tema>/` del ámbito correspondiente. |

No crees la carpeta de un change: eso lo hace [SDD start](../sdd-start/SKILL.md). Si el dueño aún es incierto, investiga en el `docs/research/` del ámbito más cercano que ya conoces y deja explícita la pregunta de propiedad. Cuando aparezca un change dueño, enlaza el material desde él y consérvalo en su ubicación. Los proyectos afectados enlazan los hallazgos de su organización o workspace.

## Escenarios y recomendaciones

1. Identifica los caminos alternativos plausibles y estima cualitativamente su probabilidad con la información disponible. Considera también el impacto. Un escenario poco probable puede requerir atención si sus consecuencias son graves.
2. Cuando la investigación de una herramienta, servicio o tecnología sugiera buenas prácticas adicionales, registra cada recomendación y explica qué problema resuelve. Presenta las recomendaciones como insumos para decidir.

## Al terminar

Entrega: los documentos del tema y un resumen de hallazgos, fuentes e incertidumbres.
Comprueba: que los índices lleguen a cada documento y que los hechos tengan fuente.
Informa: la ruta, los archivos afectados y las preguntas abiertas.
