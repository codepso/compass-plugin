# Anatomy

Reglas de la carpeta inicial de un change. En un change nuevo, [Create structure](../scripts/create_structure.py) la crea según estas reglas; al adaptar una planificación existente, se aplican a mano.

## Estructura inicial del change

Usa la [plantilla de estructura](../assets/structure-template.md).

El índice del change enlaza el overview, la deuda, la especificación, el diseño, el changelog y las tres subcarpetas. Cada índice de subcarpeta empieza con solo su título. En un change nuevo se crean los archivos de este árbol y `docs/changes/index.md` si hace falta. Las releases numeradas se definen en [Releases](releases.md). Los documentos de cada release se crean en los stages que los requieren.

## Estructura de un quick-change

Un [quick-change](../../../knowledge/sdd/rules.md#quick-change) solo tiene `index.md`, `overview.md` y `plan.md`. Create structure los crea con `--quick` y escribe en el `overview.md` la línea `**Type:** quick-change` con su [plantilla](../assets/quick-overview-template.md). Las secciones siguientes sobre discover, deuda, especificación, diseño, changelog y la tabla de releases no se aplican a un quick-change.

## Nombre de la carpeta

Sigue la regla de [Nombre de la carpeta](../../../knowledge/framework/rules.md#nombre-de-la-carpeta).

## Discover del change

No crees `discover.md` al iniciar un change. Lo crea [Discover](discover.md) cuando tiene contenido.

## Deuda del change

Crea `docs/changes/<change>/debt.md` al iniciar un change, sin entradas y con el mismo formato que las releases: usa la [plantilla de deuda](../assets/debt-template.md). Enlázalo desde el `index.md` del change con el texto `Debt`. Al adaptar un change existente, incluye en el plan su creación si falta y conserva la deuda que ya esté registrada.

## Especificación y diseño del change

Crea `docs/changes/<change>/specification.md` y `docs/changes/<change>/design.md` al iniciar un change, solo con sus títulos `# Specification` y `# Design`. Enlázalos desde el `index.md` del change con los textos `Specification` y `Design`. Al adaptar un change existente, incluye en el plan su creación si faltan. [SDD close](../../sdd-close/SKILL.md) los completa al cerrar cada release.

## Changelog del change

Crea `docs/changes/<change>/changelog.md` al iniciar un change, solo con su título `# Changelog`. Enlázalo desde el `index.md` del change con el texto `Changelog`. Al adaptar un change existente, incluye en el plan su creación si falta. [SDD close](../../sdd-close/SKILL.md) añade las líneas de cada release cerrada según la [plantilla de changelog](../../../knowledge/okf/templates/changelog-template.md).

## Overview del change

Crea `docs/changes/<change>/overview.md` al iniciar un change. Al adaptar un change existente, incluye en el plan la creación del archivo si falta o su actualización si está incompleto. Conserva el contenido válido y aplica los ajustes aprobados. Enlaza `overview.md` desde el `index.md` del change con el texto `Overview`.

Usa el objetivo o requerimiento principal que el usuario describió al iniciar o que ya está documentado. Si falta o hay versiones incompatibles, pide al usuario que lo precise antes de completar el overview.

Usa la [plantilla del overview](../assets/overview-template.md) para crear el archivo.

- **Change.** El nombre de su carpeta en `docs/changes/`. Identifica el change cuando hay varios en curso.
- **Stage y Stage Status.** El stage actual del change antes de sus releases. Empiezan en `Discover` y `En progreso` y se actualizan según el [seguimiento del change](../../../knowledge/sdd/rules.md#seguimiento-del-change).
- **Tabla de releases.** Empieza con cero filas y se ordena por número. `No.` lleva el número de la release, por ejemplo `01`. `Release` lleva su título enlazado a su `index.md` mientras está abierta, y al `changelog.md` del change cuando se cierra. Las demás columnas se completan según el [seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases).
- **Planificación existente.** Incluye una fila por cada release existente. Conserva los números, nombres y estados respaldados por la información disponible. Si falta un índice, deja el título sin enlace y señálalo en el diagnóstico. Usa `En progreso` si falta evidencia para cerrar el change o la release. Si falta evidencia sobre el stage, deja en blanco los datos que no se puedan confirmar y señálalos en el diagnóstico.

## Change en curso

El `overview.md` identifica cada change por su nombre de carpeta (**Change**). Si el usuario nombra un change, lee su `overview.md` antes de actuar. Si no lo nombra y hay varios abiertos, no supongas cuál: lista los changes sin fecha de cierre del [historial de changes](#historial-de-changes), con quién los creó, y pregunta. Por ejemplo: «¿Retomamos `exportar-members` (Ana Pérez) o `pagos-qr` (Luis Rojas)?».

## Historial de changes

`docs/changes/overview.md` guarda una fila por change del ámbito, abierto o cerrado, de la más reciente a la más antigua. `docs/changes/index.md` es solo el índice: enlaza primero el historial y después cada change abierto. El stage no se repite en el historial: está en el `overview.md` de cada change.

| Columna | Quién la escribe |
| --- | --- |
| `Change` | [Create structure](../scripts/create_structure.py), con el título enlazado. Al cerrar, queda sin enlace. |
| `Creado por` | Create structure, con `git config user.name`. Si está vacío, no crea el change. |
| `Creado el` | Create structure, con la fecha del día. |
| `Cerrado el` | `—` mientras el change está abierto. [History](../scripts/history.py) escribe la fecha al cerrarlo, desde [Close change](../../sdd-close/references/close-change.md) o desde [workspace-sync](../../workspace-sync/SKILL.md) en un proyecto migrado. |

Solo los scripts escriben el historial. Un change `Pendiente de workspace` mantiene su fila abierta hasta que `workspace-sync` lo borra del proyecto. Si un proyecto ya tenía changes y no tenía historial, el script lo crea con una fila por cada change del índice, con el autor y la fecha del commit que agregó su `overview.md`, o `—` si no hay commit. Los changes cerrados antes no se recuperan.

Por ejemplo, Ana Pérez crea `exportar-members` el 2026-12-10 y lo cierra el 2026-12-15:

```markdown
# Overview

| Change | Creado por | Creado el | Cerrado el |
| --- | --- | --- | --- |
| [Pagos QR](pagos-qr/index.md) | Luis Rojas | 2026-12-12 | — |
| Exportar members | Ana Pérez | 2026-12-10 | 2026-12-15 |
```
