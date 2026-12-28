# Discover

## Antes de empezar

Entradas: change, objetivo, ámbito y fuentes.
Si faltan entradas, pídelas al usuario; no inventes resultados. Si hay ambigüedad material, aclárala antes de actuar.

## Pasos

1. Identifica qué pide el usuario:
   - Iniciar la planificación de un change («Quiero planear algo», «Quiero definir qué construir»): sigue Start planning.
   - Adaptar una planificación existente («Ya tengo un plan, adáptalo a Compass»): sigue Adapt planning.
   - Pasar un quick-change a completo («Pasa este quick-change a completo»): sigue solo Convert quick-change, que también indica cómo continuar.
   - Si encaja con más de uno, pregunta cuál quiere.
2. Si el change es nuevo y no tiene carpeta, créalo antes con [Create](create.md).
3. Aplica [Seguimiento del change](../../../knowledge/sdd/rules.md#seguimiento-del-change) al empezar y al terminar Discover.

## Reglas

- No impongas una entrevista ni implementes código.
- Discover está completo cuando su `discover.md` cumple la regla de [Plantillas](../../../knowledge/framework/rules.md#plantillas).

## Al terminar

Entrega: los hallazgos, si hubo investigación, o el diagnóstico de adaptación, según el caso, y el `discover.md` del change.
Comprueba: que el `discover.md` refleje lo acordado y que los datos inciertos queden como `Pendiente`.
Informa: archivos afectados, evidencia y pendientes.

Continúa en [Releases](releases.md) cuando se conozca el objetivo y haya información suficiente para proponer releases.

## Recursos

- [Start planning](start-planning.md) — léelo al iniciar la planificación de un change.
- [Adapt planning](adapt-planning.md) — léelo al adaptar una planificación existente.
- [Convert quick-change](convert-quick-change.md) — léelo al pasar un quick-change a completo.
- [Convert](../scripts/convert.py) — hace la conversión; lo ejecuta ese procedimiento.
- [Research](research.md) — léelo al usar investigación en la planificación.
- [Discover template](../assets/discover-template.md) — formato del `discover.md`. Úsalo al crearlo o completarlo.
