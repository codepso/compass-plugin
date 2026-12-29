# Close quick-change

Documenta lo vigente de un quick-change y elimina su carpeta, con una sola aprobación.

## Antes de empezar

Comprueba en el `overview.md` que el stage `Verify` esté en `Terminado`, o que `Close change` esté en curso, según [Stages del quick-change](../../../knowledge/sdd/rules.md#stages-del-quick-change).

Comprueba que el trabajo esté en la rama principal según [Git](../../../knowledge/framework/git.md#release-en-la-rama-principal), en cada proyecto de la línea `**Proyectos:**` de `plan.md`, si la tiene. Si falta fusionar un pull request, detente sin cambiar nada. Cierra sobre la rama principal actualizada.

## Cerrar

Registra el stage `Close change`.

Si el `overview.md` tiene la línea `**Workspace:**`, es un change de un proyecto migrado: sigue los tres pasos de [Close change](close-change.md#antes-de-empezar) para ese caso y detente. Su knowledge lo pasa después [Workspace sync](../../workspace-sync/SKILL.md).

En los demás casos:

1. Prepara los cambios de `docs/knowledge/` y del `CHANGELOG.md` según [Preparar el knowledge](#preparar-el-knowledge).
2. Presenta, en una sola propuesta, el resultado de cada punto que comprobó Verify, los cambios por archivo y la ruta de la carpeta que se eliminará. Aclara que lo que no pasa a `docs/knowledge/` se elimina. Espera la aprobación explícita.
3. Aplica el paso 13 y la sección «Al terminar» de [Close change](close-change.md), y haz el commit de planificación.

## Preparar el knowledge

Sigue los pasos 2 a 11 de [Close change](close-change.md#pasos), incluido lo que dice «Antes de empezar» sobre `knowledge.layout: own` y los workspaces, con estas diferencias:

- El contenido sale de `plan.md`, del `overview.md` y del código que cambió. No hay `discover.md`, `specification.md`, `design.md`, `debt.md` ni `changelog.md`.
- **Features:** las reglas salen de `Debe cumplir` y la implementación, de `Decisiones técnicas`. En un workspace, los proyectos son los de la línea `**Proyectos:**` de `plan.md`.
- **Deuda:** lo que se acordó dejar para después va directamente a `knowledge/debt.md`.
- **Changelog:** escribe la línea directamente en el `CHANGELOG.md` de la raíz, en la sección que indica el paso 8. Dice, en lenguaje sencillo, qué pueden hacer ahora las personas que usan el sistema.
- **Archivos del change:** no hay `research/` ni `resources/` que mover.
