---
name: okf-readme
description: >-
  Codepso Compass: Crear o revisar el README.md de la raíz de un proyecto con Standard Readme como guía: comparar sus secciones con la plantilla y, con aprobación, completarlo o corregirlo.
  Usar cuando se pida crear o revisar el README. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No revisa otros documentos ni organiza docs/: eso lo hacen okf-organize y okf-audit.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Crear o revisar el README

## Antes de empezar

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Entradas: el proyecto. Si es ambiguo, pregunta cuál es y espera la respuesta.

Lee las instrucciones aplicables del proyecto, `docs/rules.md` si existe y la plantilla [Readme](../../knowledge/okf/templates/readme-template.md). No se requiere la base documental.

## Pasos

1. Si no existe `README.md` en la raíz, reúne del proyecto el nombre, la descripción, la instalación, el uso y la licencia, y propón el README completo con la plantilla. Lo que no encuentres queda marcado como pendiente y lo nombras en la propuesta.
2. Si existe, compáralo con la tabla de la plantilla y lista cada diferencia: secciones obligatorias que faltan, orden, descripción corta, tabla de contenidos, licencia al final y enlaces rotos. Una sección que solo enlaza su guía cumple. Contrasta la instalación y el uso, del README o de su guía, con el proyecto, como su manifiesto y sus scripts. Si no hay diferencias, informa y termina.
3. Propón los cambios concretos y espera la aprobación según la [regla de aprobación](../../knowledge/okf/rules.md#aprobación-de-cambios-en-archivos).
4. Aplica solo lo aprobado.

## Al terminar

Entrega: el `README.md` creado o corregido, o la lista de diferencias si el usuario no aprobó cambios.
Comprueba: que las secciones sigan el orden de la plantilla y que los enlaces existan.
Informa: los cambios aplicados y lo que quedó pendiente.
