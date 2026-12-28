# Verify quick-change

Comprueba cada punto del `plan.md` de un quick-change contra el resultado real.

## Antes de empezar

Comprueba en el `overview.md` que el stage `Implement` esté en `Terminado`, o que `Verify` esté en curso, según [Stages del quick-change](../../../knowledge/sdd/rules.md#stages-del-quick-change).

Comprueba que el trabajo esté en la rama principal según [Git](../../../knowledge/framework/git.md#release-en-la-rama-principal), en cada proyecto de la línea `**Proyectos:**` de `plan.md`, si la tiene. Si falta fusionar un pull request, detente sin cambiar nada. Comprueba sobre la rama principal actualizada.

## Pasos

1. Registra el stage `Verify`.
2. Comprueba cada punto de `Debe cumplir` contra el resultado real: ejecuta la comprobación de sus tareas y las pruebas del proyecto. Una tarea marcada no demuestra que el punto se cumpla.
3. Muestra cada punto con lo observado y su resultado: `Cumple` o `No cumple`.
4. Si todos se cumplen, marca el stage `Verify` como `Terminado`. Si alguno no se cumple, vuelve a `- [ ]` las tareas de ese punto, registra el stage `Implement` en `En progreso` y explica la diferencia: se corrige con [Implement quick-change](implement-quick-change.md).
5. Haz el [commit de planificación](../../../knowledge/framework/git.md#commits-de-planificación).

## Al terminar

Informa el resultado de cada punto. Si todos se cumplen, sigue Close, con [`sdd-close`](../../sdd-close/SKILL.md).
