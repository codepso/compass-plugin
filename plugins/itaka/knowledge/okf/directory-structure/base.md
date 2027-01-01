# Base

Esta variante describe la organización de `docs/` según OKF de Itaka en organizaciones, workspaces y proyectos de **software**. La estructura de un agente educativo se describe en la [variante para tutores](tutor.md).

## Organización y workspace

Una organización y un workspace usan la misma distribución. Cada uno tiene su propio `AGENTS.md` y su propia documentación:

```text
<organization-or-workspace>/
├── AGENTS.md
├── CHANGELOG.md
└── docs/
    ├── rules.md
    ├── index.md
    ├── catalog.md
    ├── automation/
    │   └── index.md
    ├── knowledge/
    │   ├── index.md
    │   ├── overview.md
    │   ├── architecture.md
    │   ├── roles.md
    │   ├── integrations.md
    │   ├── debt.md
    │   └── features/
    │       └── <feature>.md
    ├── research/
    │   └── index.md
    ├── resources/
    │   ├── index.md
    │   └── guides/
    │       └── index.md
    ├── changes/
    │   ├── index.md
    │   └── overview.md
    └── triage/
        └── index.md
```

`docs/catalog.md` enumera los elementos directos y sus relaciones: los workspaces y proyectos directos de una organización, o los proyectos de un workspace. En un workspace, Itaka lo genera según [Workspace](workspace.md). Está junto a `docs/index.md` porque sirve para recorrer todo el ámbito. `docs/research/` y `docs/resources/` forman parte de la estructura base del ámbito.

## Knowledge

`docs/knowledge/` es lo que el producto es y cómo funciona hoy. Lo escribe el agente al cerrar un change y lo aprueba el usuario. Cada ámbito tiene el suyo, y leerlo debe bastar para entender ese ámbito.

| Archivo | Qué contiene | Cuándo existe | Plantilla |
| --- | --- | --- | --- |
| `index.md` | Enlaces a todos los documentos, incluida cada feature. | Siempre | — |
| `overview.md` | Resumen del producto: para qué sirve, quién lo usa y qué hace. | Siempre | [Overview](../templates/overview-template.md) |
| `architecture.md` | De qué piezas está hecho, cómo se conectan y sus temas técnicos. | Si hay algo que explicar | [Architecture](../templates/architecture-template.md) |
| `roles.md` | Qué roles hay y qué puede hacer cada uno. Los permisos solo se escriben aquí. | Si hay roles | [Roles](../templates/roles-template.md) |
| `integrations.md` | Servicios de terceros: para qué, quién los usa y qué pasa si fallan. | Si hay integraciones | [Integrations](../templates/integrations-template.md) |
| `debt.md` | Lo que funciona, pero quedó por mejorar, agrupado por feature. | Si hay deuda | [Debt](../templates/debt-template.md) |
| `features/<feature>.md` | Una parte del producto: qué se puede hacer, sus reglas de negocio y cómo está hecha. | Una por parte del producto | [Feature](../templates/feature-template.md) |

`features/` no tiene índice propio: `knowledge/index.md` enlaza cada feature. Una feature no es un change: varios changes pueden modificar la misma feature, y un change puede no modificar ninguna. Cada documento describe el estado actual, sin historia: lo entregado se anota en el [changelog](#changelog). Los documentos solo se crean con contenido vigente, verificado y revisado.

### Ejemplo

Un proyecto de puntos canjeables, con dos features:

```text
docs/knowledge/
├── index.md
├── overview.md          # para qué sirve, sus usuarios y sus dos features
├── roles.md             # member y Finanzas, con sus permisos
├── integrations.md      # PayPal: para qué se usa y qué pasa si falla
├── debt.md              # en Puntos: guardar el resultado de cada transferencia
└── features/
    ├── members.md
    └── puntos.md
```

`features/puntos.md`:

```markdown
# Puntos

Permite a los members cobrar los puntos que ganaron.

## Funcionalidades

**Web**
- Ver el saldo de puntos
- Canjear puntos por PayPal

**Control Panel**
- Aprobar o rechazar una transferencia

## Reglas

- Cada 100 puntos valen 1 USD.
- El canje por PayPal requiere al menos 1000 puntos.
- Una transferencia de más de 500 USD necesita aprobación.

## Ejemplos

| Situación | Resultado |
| --- | --- |
| Un member con 999 puntos pide un canje por PayPal | Se rechaza |
| Un member con 1000 puntos pide un canje por PayPal | Se acepta |

## Implementación

- **Validación del canje:** se comprueba en el backend antes de descontar los puntos, para que no dependa de la web.
```

## Changelog

`CHANGELOG.md`, en la raíz del ámbito y fuera de `docs/`, dice qué se entregó y cuándo. Hay uno solo. Lo escribe el agente al cerrar un change: si ya existe, agrega sus líneas y conserva lo demás; si no, lo crea con el primer change cerrado. `docs/knowledge/index.md` lo enlaza.

La sección donde se escribe está en [Changelog template](../templates/changelog-template.md#changelogmd-de-la-raíz).

## Organización propia

Un proyecto que ya tiene su propia organización en `docs/knowledge/`, y cuyo equipo la entiende así, la conserva. Lo declara `knowledge.layout: own` en `.itaka/config.yaml`; [Setup](../../../skills/setup/SKILL.md) lo propone cuando encuentra en `docs/knowledge/` algo fuera de la estructura de [Knowledge](#knowledge), y el usuario lo aprueba.

Con `own`:

- Itaka no crea `overview.md` ni `features/`, y no convierte nada.
- Al cerrar un change, el agente propone qué documento existente actualizar y el usuario lo aprueba.
- `debt.md` se crea en `docs/knowledge/` con su plantilla, si el proyecto no tiene ya un lugar para eso.

Por ejemplo, Itaka conserva `docs/knowledge/framework/`, `okf/` y `sdd/`.

## Proyecto de software

Un proyecto tiene la misma estructura que un workspace, sin `catalog.md`:

```text
<project>/
├── AGENTS.md
├── CHANGELOG.md
└── docs/
    ├── rules.md
    ├── index.md
    ├── automation/
    │   └── index.md
    ├── knowledge/
    │   ├── index.md
    │   ├── overview.md
    │   └── features/
    ├── research/
    │   └── index.md
    ├── resources/
    │   ├── index.md
    │   └── guides/
    │       └── index.md
    ├── changes/
    │   ├── index.md
    │   └── overview.md
    └── triage/
        └── index.md
```

`CHANGELOG.md` y los demás archivos de `knowledge/` se crean cuando tienen contenido.

## Changes

`docs/changes/` reúne los changes del ámbito. Su índice enlaza el historial y los changes abiertos. `overview.md` es el historial: una fila por change, abierto o cerrado, con quién lo creó y cuándo se creó y se cerró.

```text
docs/changes/
├── index.md
├── overview.md
└── <change>/
```

Al cerrar un change, lo vigente pasa a `knowledge/`, su carpeta se elimina y su fila del historial queda con la fecha de cierre.

En proyectos de software, SDD define el árbol de changes y releases y el contenido de cada documento. [Change structure](../../sdd/change-structure.md).

Un proyecto de software incluye además las carpetas de [Agent folders](agent-folders.md).

## Diferencias entre ámbitos

| Ámbito | Catálogo | Contenido de `knowledge/` |
| --- | --- | --- |
| Organización | `docs/catalog.md`: workspaces y proyectos directos. | La estructura de [Knowledge](#knowledge), si existe contenido verificado. |
| Workspace | `docs/catalog.md`: proyectos del workspace. | La estructura de [Knowledge](#knowledge). |
| Proyecto de software | No tiene catálogo. | La estructura de [Knowledge](#knowledge). |

## Ubicación de documentos

Elige la carpeta según la función del documento. Las rutas parten de la raíz del ámbito al que pertenece el contenido. Busca primero si ya existe un documento que cumpla la misma función y actualízalo cuando corresponda. Al crear o mover un documento, actualiza el `index.md` de la carpeta y los enlaces afectados.

| Contenido | Carpeta |
| --- | --- |
| Solo agentes y prompts: instrucciones escritas para un agente. Si el documento le explica algo a una persona, es una guía, aunque un agente ejecute los pasos | `docs/automation/` |
| Funcionalidades, reglas de negocio e implementación vigentes de una parte del producto | `docs/knowledge/features/<feature>.md` |
| Visión general, arquitectura, roles, integraciones y deuda | `docs/knowledge/`: `overview.md`, `architecture.md`, `roles.md`, `integrations.md` y `debt.md` |
| Lo entregado | `CHANGELOG.md`, en la raíz |
| Ideas, hipótesis y cambios propuestos | `docs/changes/`. Para un change de software, consulta [Change structure](../../sdd/change-structure.md). |
| Investigación y evidencia general del ámbito, según [Research](../rules.md#research) | `docs/research/` |
| Referencias, ejemplos y anexos compartidos del ámbito | `docs/resources/` |
| Guías del proyecto para personas, como instalar, configurar o usar el sistema | `docs/resources/guides/` |
| Documentos anteriores a Itaka, pendientes de organizar | `docs/triage/` |

`docs/triage/` reúne la documentación que el proyecto tenía antes de adoptar Itaka. [OKF organize](../../../skills/okf-organize/SKILL.md) la pasa allí; después se organiza documento por documento hasta vaciarla. Su contenido no es conocimiento vigente.

Para la investigación y los anexos de un change en planificación, consulta sus carpetas en [Change structure](../../sdd/change-structure.md#changes-y-releases).

## Reglas comunes

- `docs/rules.md` guarda las reglas del proyecto, con la tabla de ubicación de documentos, y `.itaka/rules.md`, las de Itaka. Los crea [Setup](../../../skills/setup/SKILL.md), que también agrega al `AGENTS.md` raíz la instrucción de leerlos; las skills de OKF no modifican ese archivo. En organizaciones y workspaces, la navegación documental incluye `docs/catalog.md`.

Una propuesta aprobada ubicada en `docs/changes/` permanece allí hasta que el cambio entre en vigor. Solo después de verificar y revisar el estado resultante se crean o actualizan los documentos de `knowledge/`. Los borradores y las afirmaciones sin verificar no se publican como conocimiento vigente.

## Formato de los documentos

Aplica [OKF organize](../../../skills/okf-organize/SKILL.md) para revisar nombres, títulos, índices, enlaces e instrucciones compartidas. Publica en `knowledge/` contenido vigente, verificado y revisado. Quien genera el documento puede contrastar su contenido con el código y aprobarlo cuando corresponda.
