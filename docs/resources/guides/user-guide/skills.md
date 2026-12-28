# Qué hace cada skill

Compass tiene 14 skills. No necesitas recordarlas: puedes pedir cada cosa con tus palabras, o escribir `/codepso:compass` para ver qué sigue. Usa el comando cuando quieras asegurarte de activar la skill correcta.

## Para empezar

| Skill | Para qué sirve |
| --- | --- |
| `/codepso:compass` | El punto de entrada. `status` muestra en qué está cada trabajo, `next` propone el siguiente paso, `new` empieza algo nuevo y `help` muestra la ayuda. |

## Para preparar un proyecto

| Skill | Para qué sirve |
| --- | --- |
| `/codepso:setup` | Configura Compass en el proyecto. Se usa una sola vez. |
| `/codepso:okf-create` | Crea las carpetas de `docs/`. La usa `setup` al terminar. |
| `/codepso:okf-organize` | Pasa la documentación que ya existía a `docs/triage/`, para revisarla después. |

## Para hacer un trabajo

Son las 4 phases, y se usan en este orden. Sirven para un [trabajo grande](full-change.md) y para uno [sencillo](quick-change.md), que tiene menos stages.

| Skill | Para qué sirve | Stages de un trabajo grande | Stages de un trabajo sencillo |
| --- | --- | --- | --- |
| `/codepso:sdd-start` | Contar la idea, aclarar las dudas y dividir el trabajo en releases. También pasa un quick-change a trabajo grande. | Create, Discover, Releases | Create |
| `/codepso:sdd-propose` | Acordar qué debe cumplir, cómo se hará y las tareas. | Specify, Design, Tasks | Plan |
| `/codepso:sdd-apply` | Programar las tareas y comprobar el resultado. | Implement, Verify | Implement, Verify |
| `/codepso:sdd-close` | Cerrar cada release y, al final, el change. | Close release, Close change | Close change |

## Para la documentación

| Skill | Para qué sirve |
| --- | --- |
| `/codepso:okf-research` | Investigar un tema y guardar lo aprendido en `docs/research/` o en el change. |
| `/codepso:okf-readme` | Crear o revisar el `README.md` con Standard Readme como guía. Te muestra qué falta y lo corrige si apruebas. |
| `/codepso:okf-audit` | Comparar la documentación con el código que cambió desde la última revisión. Por cada diferencia, te pregunta cuál está bien. |

## Para un workspace

Lo explica [Trabajar con varios proyectos](workspace.md).

| Skill | Para qué sirve |
| --- | --- |
| `/codepso:workspace-migrate` | Pasar la documentación de un proyecto al workspace. |
| `/codepso:workspace-sync` | Regenerar el catálogo y pasar al workspace lo que dejaron pendiente los proyectos migrados. |

## La que no necesitas pedir

| Skill | Para qué sirve |
| --- | --- |
| `/codepso:code-rules` | Las reglas que el agente sigue al cambiar código, pruebas o configuración. Se aplica sola. |
