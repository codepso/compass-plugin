# Design

## Antes de empezar

Entradas: la especificación acordada, el estado técnico del proyecto y las decisiones pendientes de la release.
Si falta definir un requisito, aplica [Corrección de lo aprobado](../../../knowledge/sdd/rules.md#corrección-de-lo-aprobado).

## Pasos

1. Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Design.
2. Lee los `AGENTS.md` aplicables, el `specification.md` y el `debt.md` de la release y el `design.md` del change.
3. Decide cómo cumplir cada requisito. Si hay decisiones técnicas que documentar, redacta el `design.md` en la raíz de la release; si no, no lo crees. Si la release cambia código, usa la [plantilla](../assets/design-template.md).
4. Revisa las decisiones de posponer que llegan del plan o de Specify y las que surjan al diseñar, y regístralas en el `debt.md` según [Deuda por release](../../../knowledge/sdd/rules.md#deuda-por-release), aunque no haya `design.md`.
5. Guarda el borrador y aplica la regla de seguimiento al completar Design. No pidas aprobación ni hagas un commit: [Tasks](tasks.md) los presenta juntos. Si hay una decisión que solo el usuario puede tomar, como elegir entre servicios con costos distintos, pregúntala antes de seguir.

## Al terminar

Entrega: el `design.md` de la release, si hacía falta, y su `debt.md` actualizado.
Comprueba: que cada decisión responda a un requisito de la especificación y que cada pendiente explique por qué se pospone.
Informa: las rutas, las decisiones tomadas y la deuda registrada.

Por ejemplo, en la release de pagos con tarjeta:

```text
docs/changes/pagos-en-linea/releases/01-aceptar-pagos-con-tarjeta/
├── design.md    # cómo se confirma el pago y se actualiza el pedido
└── debt.md      # registra el reintento automático si se acordó posponerlo
```

Continúa en [Tasks](tasks.md) sin esperar.

## Recursos

- [Design template](../assets/design-template.md) — formato del `design.md` de una release con cambios de código; úsalo al redactarlo.
