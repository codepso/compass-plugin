# Close release

Pasa al change lo que sigue siendo útil de la release y elimina su carpeta. El `changelog.md` del change conserva lo que entregó la release.

## Antes de empezar

Comprueba que [Verify](../../sdd-apply/references/verify.md) haya terminado según [Stage anterior](../../../knowledge/sdd/rules.md#stage-anterior).

## Pasos

1. Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Close release.
2. Lee el `tasks.md` de la release y comprueba que todas sus tareas estén marcadas como terminadas (`- [x]`). Si falta alguna, detente e indica cuáles: se completan con [Implement](../../sdd-apply/references/implement.md) antes de cerrar.
3. Prepara la deuda: copia cada entrada del `debt.md` de la release a la misma sección del `debt.md` del change, con su texto sin cambios, y añade debajo una línea `- Origen:` con el número y el título de la release, sin enlace. No copies las entradas que solo enlazan a la deuda de otra release. Si la sección dice `Sin deuda registrada.`, reemplázalo por la primera entrada.
4. Prepara el resumen de la especificación con la [plantilla de resumen](../assets/release-summary-template.md) y añádelo al `specification.md` del change:
   - Las reglas de negocio principales y lo que la release aporta, en pocas viñetas, sin tecnicismos ni frases ambiguas.
   - Los criterios de aceptación que siguen vigentes, junto a la regla que comprueban. Deja fuera los que solo servían para verificar la entrega, como los que indican que algo todavía no se hace o los que comprueban el despliegue.
5. Si la release tiene `design.md`, prepara el resumen del diseño con la misma plantilla y añádelo al `design.md` del change: las decisiones importantes y su motivo, sin detalles técnicos. Si el diseño describe un recorrido y sus piezas, toma las decisiones de las piezas nuevas y las modificadas, sin rutas ni nombres de archivos.
6. Prepara las líneas de la release y añádelas a la sección `Unreleased` del `changelog.md` del change, según la [plantilla de changelog](../../../knowledge/okf/templates/changelog-template.md#change). Cada línea va en `Added`, `Changed`, `Removed` o `Fixed` y dice, en lenguaje sencillo, qué pueden hacer ahora las personas que usan el sistema o qué cambió para ellas. Si la release no cambia nada para ellas, indica qué cambió en el sistema; por ejemplo, que la base de datos de desarrollo ya está disponible.
7. Prepara la eliminación de la carpeta de la release:
   - En el `overview.md`, el título de la release pasa a enlazar el `changelog.md` del change.
   - Quita la release de `releases/index.md`.
   - Busca los enlaces a la carpeta desde otros documentos del change, como la deuda o el diseño de otras releases, y reemplázalos por un enlace a lo copiado en el change o por el título de la release sin enlace.
8. Presenta la deuda copiada, los dos resúmenes, las líneas del changelog, los enlaces que cambian y la ruta de la carpeta que se eliminará. Aclara que lo que no se pasó al change se elimina. Espera la aprobación explícita.
9. Antes de aplicar, vuelve a leer los documentos del change que vas a cambiar. Si cambiaron desde que preparaste la propuesta, actualízala y preséntala de nuevo. Después, aplica los cambios aprobados, elimina la carpeta de la release y aplica la regla de seguimiento al cerrar la release.

Por ejemplo, al cerrar la release `01` de `pagos-en-linea`, el `specification.md` del change recibe:

```markdown
## 01 — Aceptar pagos con tarjeta

- Un pedido solo pasa a pagado cuando el pago se aprueba.
  - **Dado** un pedido pendiente, **cuando** el pago se aprueba, **entonces** el pedido queda pagado.
- Un pago rechazado deja el pedido pendiente y avisa al cliente.
  - **Dado** un pedido pendiente, **cuando** el pago se rechaza, **entonces** el pedido sigue pendiente y el cliente recibe un aviso.
```

Y el `debt.md` del change recibe, en `Deuda de diseño`:

```markdown
- Reintento automático de pagos fallidos: se pospone hasta medir cuántos pagos fallan.
  - Origen: 01 — Aceptar pagos con tarjeta
```

Después, la carpeta `releases/01-aceptar-pagos-con-tarjeta/` ya no existe.
