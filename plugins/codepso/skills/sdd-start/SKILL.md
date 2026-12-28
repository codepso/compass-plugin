---
name: sdd-start
description: >-
  Codepso Compass: Iniciar un change: crear su carpeta en docs/changes, aclarar las dudas en su discover.md y dividirlo en releases. También adapta una planificación existente, revisa las releases y pasa un quick-change a change completo.
  Usar cuando se pida iniciar un change, requerimiento o tarea, planificarlo, aclarar su alcance, o proponer o revisar sus releases, y cuando el usuario elija trabajar algo nuevo con Compass. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No define requisitos, diseño ni tareas (sdd-propose) ni es para investigar un tema sin un change (okf-research).
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Start

Primera phase de SDD: crear el change, aclarar las dudas y dividirlo en releases. Se hace una vez por change.

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`. Si no puedes abrir un archivo, revisa esa ruta.

Lee y cumple [Project configuration](../../knowledge/sdd/rules.md#configuración-del-proyecto) para el proyecto objetivo.

## Stages

| Stage | Instrucciones | Cuándo se detiene |
| --- | --- | --- |
| Create | [Create](references/create.md) | Se aprueban el nombre, el objetivo y el tipo |
| Discover | [Discover](references/discover.md) | Se responden preguntas |
| Releases | [Releases](references/releases.md) | Se aprueban las releases |

## Pasos

1. Identifica qué pide el usuario:
   - **Algo nuevo,** o no existe un change para su idea: empieza en Create.
   - **Adaptar una planificación existente,** o **pasar un quick-change a completo:** ve a Discover.
   - **Revisar las releases,** o agregar una: ve a Releases.
   - **Continuar un change:** aplica [Stage que toca](../../knowledge/sdd/rules.md#stage-que-toca).
2. Sigue los stages en orden. En un [quick-change](../../knowledge/sdd/rules.md#stages-del-quick-change) solo existe Create, y después se continúa con Plan.

## Al terminar

Informa la ruta del change, las releases creadas y que sigue Propose, con [`sdd-propose`](../sdd-propose/SKILL.md).
