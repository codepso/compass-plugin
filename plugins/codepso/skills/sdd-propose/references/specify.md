# Specify

## Antes de empezar

Entradas: la release elegida, el resultado acordado, la solicitud del usuario y las fuentes pertinentes.
Si cambia lo que debe lograr la release, aplica [Corrección de lo aprobado](../../../knowledge/sdd/rules.md#corrección-de-lo-aprobado).

## Pasos

1. Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Specify.
2. Lee los `AGENTS.md` aplicables, el plan de la release en `overview.md`, el `index.md` y el `debt.md` de la release y, si existe, la feature vigente en `docs/knowledge/features/<feature>.md` o, con `knowledge.layout: own` en `.codepso/config.yaml`, el documento de `docs/knowledge/` que la describe.
3. Redacta el `specification.md` en la raíz de la release con la [plantilla](../assets/specification-template.md):
   - Incluye solo requisitos comprobables. Las decisiones técnicas son de Design y el trabajo ejecutable, de Tasks.
   - Expresa los límites como reglas; no añadas secciones de Alcance, Incluye o No incluye.
   - Si el change ya tiene una especificación vigente, describe solo lo que cambia.
   - No inventes requisitos que no estén en la solicitud o en sus fuentes.
4. Marca como decisión pendiente lo que no pertenezca a esta release o falte decidir.
5. Presenta el contenido, la ruta y las decisiones pendientes, y espera la aprobación explícita.
6. Guarda el `specification.md` aprobado y aplica la regla de seguimiento al completar Specify.

## Al terminar

Entrega: el `specification.md` de la release, con objetivo, usuarios y contexto, reglas de negocio y criterios de aceptación.
Comprueba: que cada criterio de aceptación se pueda verificar y enlace la regla que comprueba.
Informa: la ruta, las decisiones pendientes y la deuda que afecte a la especificación.

Por ejemplo, la especificación para aceptar pagos con tarjeta se guarda en:

```text
docs/changes/pagos-en-linea/releases/01-aceptar-pagos-con-tarjeta/
└── specification.md
```

Un criterio de aceptación podría indicar que, cuando el pago se aprueba, el pedido aparece como pagado y el cliente ve la confirmación.

Cuando se acuerde la especificación, continúa en [Design](design.md).

## Recursos

- [Specification template](../assets/specification-template.md) — formato del `specification.md`; úsalo al redactarlo.
