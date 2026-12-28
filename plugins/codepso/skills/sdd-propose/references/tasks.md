# Tasks

## Antes de empezar

Entradas: la especificación de la release, su diseño si existe, sus dependencias y la deuda que le corresponda.
Si falta definir un requisito o una decisión técnica, aplica [Corrección de lo aprobado](../../../knowledge/sdd/rules.md#corrección-de-lo-aprobado).

## Pasos

1. Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Tasks.
2. Lee los `AGENTS.md` aplicables, el `specification.md`, el `design.md` y el `debt.md` de la release y el `design.md` del change.
3. Vincula cada regla de negocio y cada criterio de aceptación con una tarea, o con evidencia de que ya se cumple, y con una forma de verificarlo.
4. Define el trabajo mínimo para construir, desplegar y verificar la release. Incluye los estados de éxito, rechazo, error o reintento que pida la especificación. Si el `design.md` lista piezas nuevas, piezas que se modifican o preparación de datos, cubre cada una con una tarea. No agregues mejoras opcionales como si fueran requisitos.
5. Redacta el `tasks.md` en la raíz de la release con la [plantilla](../assets/tasks-template.md):
   - Cada tarea lleva identificador, verbo, resultado, requisito de origen, verificación y dependencias reales.
   - Separa las tareas que tengan responsables o verificaciones independientes.
   - Si una tarea depende de otra release, decláralo.
   - En la primera release de un change cuyo `discover.md` tiene la sección `Paso a change completo`, incluye sus tareas terminadas como `- [x]`, con la comprobación que ya pasaron en `Verificación`. Comprueba antes que su código exista, en la rama que indica esa sección o en la principal.
   - No inventes requisitos; deja las dudas en `Decisiones pendientes`.
6. Presenta en una sola propuesta, primero, las decisiones técnicas del `design.md` y la deuda que se registra en `debt.md` y, después, la cobertura y el `tasks.md`. Espera la aprobación explícita. Si el usuario pide un ajuste, corrige todos los documentos afectados antes de volver a presentarlos.
7. Con la aprobación, guarda los documentos, aplica la regla de seguimiento al completar Tasks y haz un solo commit de planificación con Design y Tasks.

## Al terminar

Entrega: el `tasks.md` de la release, aprobado junto con su `design.md` y su `debt.md`.
Comprueba: que cada regla y criterio tenga cobertura, que cada tarea tenga una fuente y que haya pasos para verificar y desplegar la release.
Informa: la ruta, la cobertura y las decisiones pendientes.

Por ejemplo:

```text
docs/changes/pagos-en-linea/releases/01-aceptar-pagos-con-tarjeta/
└── tasks.md
```

Una tarea podría ser «Actualizar el estado del pedido al recibir un pago aprobado». Su comprobación sería ejecutar un pago de prueba y confirmar que el pedido queda pagado.

Con Tasks termina Propose. Sigue Apply, con [`sdd-apply`](../../sdd-apply/SKILL.md).

## Recursos

- [Tasks template](../assets/tasks-template.md) — formato del `tasks.md`; úsalo al redactarlo.
