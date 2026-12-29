# Change structure

Aquí se describe la organización de `docs/changes/` para desarrollo guiado por especificaciones. La vista general de `docs/` está en [Base](../okf/directory-structure/base.md).

## Changes y releases

`docs/changes/` agrupa el trabajo por change, nombrado por la feature que representa. El árbol muestra cómo se ve el change cuando las releases ya tienen sus documentos.

```text
<project>/docs/changes/
├── index.md
├── overview.md
└── <change>/
    ├── index.md
    ├── overview.md
    ├── discover.md
    ├── debt.md
    ├── specification.md
    ├── design.md
    ├── changelog.md
    ├── releases/
    │   ├── index.md
    │   └── NN-<verbo>-<feature>/
    │       ├── index.md
    │       ├── debt.md
    │       ├── design.md
    │       ├── specification.md
    │       └── tasks.md
    ├── research/
    │   └── index.md
    └── resources/
        └── index.md
```

Un [quick-change](rules.md#quick-change) solo tiene tres archivos:

```text
<project>/docs/changes/<change>/
├── index.md
├── overview.md     # objetivo, tipo y stage
└── plan.md         # qué debe cumplir, decisiones técnicas y tareas
```

En `docs/changes/`:

- `index.md` — enlaza el historial y cada change abierto.
- `overview.md` — [historial de changes](../../skills/sdd-start/references/anatomy.md#historial-de-changes): una fila por change, con quién lo creó y cuándo se creó y se cerró.

En cada `<change>/` completo:

- `index.md` — enlaza el overview, el `discover.md`, la deuda, la especificación, el diseño, el changelog y las subcarpetas.
- `overview.md` — objetivo del change y seguimiento de sus releases.
- `discover.md` — lo descubierto sobre el requerimiento. Lo crea [Discover](../../skills/sdd-start/references/discover.md), no [Create](../../skills/sdd-start/references/create.md).
- `debt.md` — deuda técnica del conjunto.
- `specification.md` — resumen de las reglas de negocio de las releases cerradas.
- `design.md` — resumen de las decisiones técnicas de las releases cerradas.
- `changelog.md` — lo que entregó cada release cerrada, según la [plantilla de changelog](../okf/templates/changelog-template.md).
- `releases/` — una carpeta numerada por release, con su especificación, diseño, tareas y deuda.
- `research/` y `resources/` — investigación, una carpeta por tema según [OKF research](../../skills/okf-research/SKILL.md), y anexos del change.
