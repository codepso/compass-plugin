---
name: sdd-propose
description: >-
  Codepso Compass: Preparar una release antes de programarla: su specification.md con reglas y criterios de aceptación, su design.md con las decisiones técnicas y su tasks.md. En un quick-change, escribir o retomar su plan.md.
  Usar cuando se pida especificar, diseñar o preparar las tareas de una release, o el plan de un quick-change. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No crea el change ni sus releases (sdd-start) ni programa (sdd-apply).
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Propose

Segunda phase de SDD: acordar qué debe cumplir una release, cómo se hará y sus tareas. Se repite en cada release.

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`. Si no puedes abrir un archivo, revisa esa ruta.

Lee y cumple [Project configuration](../../knowledge/sdd/rules.md#configuración-del-proyecto) para el proyecto objetivo.

## Stages

En un change completo:

| Stage | Instrucciones | Cuándo se detiene |
| --- | --- | --- |
| Specify | [Specify](references/specify.md) | Se aprueba la especificación |
| Design | [Design](references/design.md) | No se detiene |
| Tasks | [Tasks](references/tasks.md) | Se aprueban Design y Tasks juntos |

En un [quick-change](../../knowledge/sdd/rules.md#stages-del-quick-change):

| Stage | Instrucciones | Cuándo se detiene |
| --- | --- | --- |
| Plan | [Plan](references/plan.md) | Se aprueba el plan |

## Pasos

1. Aplica [Stage que toca](../../knowledge/sdd/rules.md#stage-que-toca) y sigue el archivo de ese stage.
2. Continúa con los stages siguientes hasta terminar la phase. No cambies código.

## Al terminar

Informa los documentos aprobados y que sigue Apply, con [`sdd-apply`](../sdd-apply/SKILL.md).
