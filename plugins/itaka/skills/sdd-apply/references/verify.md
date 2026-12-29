# Verify

## Antes de empezar

Entradas: los criterios de aceptación del `specification.md`, el cambio implementado y la evidencia de Implement.
Comprueba que la release esté en la rama principal según [Git](../../../knowledge/framework/git.md#release-en-la-rama-principal); en un workspace, en cada proyecto de la release, según [Workspace](../../../knowledge/framework/git.md#workspace). Verifica sobre la rama principal actualizada, no sobre la rama de la release.

## Pasos

1. Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Verify.
2. Lee los `AGENTS.md` aplicables, el `specification.md`, el `tasks.md` y el informe de Implement de la release.
3. Comprueba cada criterio de aceptación contra el resultado real: ejecuta las pruebas necesarias o revisa el estado real de los recursos.
4. Relaciona cada criterio con lo observado, su evidencia y su resultado: `Cumple` o `No cumple`, con la diferencia encontrada.
5. Si todos los criterios se cumplen, aplica la regla de seguimiento al completar Verify. Si hay diferencias, indica a qué stage vuelve la release según su causa: [Design](../../sdd-propose/references/design.md), [Tasks](../../sdd-propose/references/tasks.md) o [Implement](implement.md).
6. Haz el [commit de planificación](../../../knowledge/framework/git.md#commits-de-planificación) con el `overview.md` actualizado.

## Reglas

- No des por cumplido un criterio porque existan archivos o las tareas estén marcadas; compruébalo con evidencia.

## Al terminar

Entrega: un informe que relaciona cada criterio de aceptación con lo observado, su evidencia y su resultado.
Comprueba: que cada criterio tenga evidencia.
Informa: los resultados, las diferencias y, si las hay, a qué stage vuelve la release.

Por ejemplo, para la release de pagos con tarjeta:

| Criterio | Qué se observó | Resultado |
| --- | --- | --- |
| Un pago aprobado marca el pedido como pagado. | El pedido de prueba quedó pagado y el cliente vio la confirmación. | Cumple |

Si se cumplen todos los criterios, la fila `01` de `docs/changes/pagos-en-linea/overview.md` muestra `Verify` en `Stage` y `Terminado` en `Stage Status`; `Release Status` sigue en `En progreso`.

Cuando se cumplan todos los criterios, termina Apply. Sigue Close, con [`sdd-close`](../../sdd-close/SKILL.md).
