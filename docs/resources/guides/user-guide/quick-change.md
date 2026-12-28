# Hacer un trabajo sencillo

Un trabajo sencillo es un **quick-change**: un change que se acuerda en un solo plan, sin releases. Usa las mismas 4 phases que un [trabajo grande](full-change.md), con menos stages.

## Cuándo es sencillo

Al contar tu idea, Compass revisa cuatro condiciones en el código. Si se cumplen todas, te propone un quick-change:

| Condición | Qué significa |
| --- | --- |
| No afecta a otros | No quita, renombra ni cambia algo que otra parte del sistema usa, como un endpoint o un campo. Agregar sí se puede. |
| Es pequeño | Da un solo resultado y tiene cinco tareas como máximo. |
| Está claro | No queda ninguna decisión pendiente. |
| No es delicado | No cambia la base de datos, los permisos, los pagos, los servicios externos ni la infraestructura. |

Compass te muestra en qué se basa, como «Nadie más usa este campo». Si no puede comprobar una condición, la cuenta como no cumplida. Tú decides el tipo.

Por ejemplo:

| Trabajo | Tipo | Por qué |
| --- | --- | --- |
| Mostrar en la web el apellido, que ya está guardado | Sencillo | Cumple las cuatro |
| Mostrar el apellido, pero hay que crear la columna | Grande | Cambia la base de datos |
| Cambiar el campo `nombre` por `nombreCompleto` en el endpoint | Grande | Afecta a quien usa el campo |
| Crear un módulo de referidos | Grande | No es pequeño |

## El camino

Cada **phase** es una skill y tiene sus **stages**:

| Phase | Skill | Stages |
| --- | --- | --- |
| [1. Start](#1-start) | `/codepso:sdd-start` | Create |
| [2. Propose](#2-propose) | `/codepso:sdd-propose` | Plan |
| [3. Apply](#3-apply) | `/codepso:sdd-apply` | Implement → Verify |
| [4. Close](#4-close) | `/codepso:sdd-close` | Close change |

```mermaid
flowchart LR
    A["Phase 1: Start<br>Create"] --> B["Phase 2: Propose<br>Plan"]
    B --> C["Phase 3: Apply<br>Implement"]
    C --> D{"Phase 3: Apply<br>Verify"}
    D -- "No cumple" --> C
    D -- "Cumple" --> E["Phase 4: Close<br>Close change"]
    E --> K[("docs/knowledge/<br>y CHANGELOG.md")]
    C -. "Deja de ser sencillo" .-> F["Pasar a trabajo grande"]
```

Después de Create, Compass sigue directo con Plan. En las demás phases, te dice cuál sigue y espera a que la pidas.

## 1. Start

Crea el change. Di «Tengo un nuevo requerimiento» o usa `/codepso:sdd-start`.

### Create

- **Qué hace:** escucha tu idea y revisa las cuatro condiciones en el código.
- **Qué apruebas:** el nombre de la carpeta, el objetivo y que sea un quick-change, en una sola pregunta.
- **Qué se guarda:** la carpeta del change en `docs/changes/`.

## 2. Propose

Acuerda el trabajo en un solo plan. Empieza sola después de Create. Para retomarla, usa `/codepso:sdd-propose`.

### Plan

- **Qué hace:** escribe qué debe cumplir el trabajo, las decisiones técnicas si las hay y las tareas. Reemplaza a Discover, Releases, Specify, Design y Tasks.
- **Qué apruebas:** el plan completo, una sola vez.
- **Qué se guarda:** `plan.md`.

## 3. Apply

Programa el plan y comprueba que cumple. Di «Implementa el change» o usa `/codepso:sdd-apply`.

### Implement

- **Qué hace:** programa las tareas una por una y ejecuta las pruebas.
- **Qué apruebas:** si trabaja en una rama nueva o en la actual y, si es nueva, abrir el pull request.
- **Qué se guarda:** el código, con un commit por tarea.

### Verify

- **Qué hace:** comprueba cada punto del plan con el resultado real y lo muestra: `Cumple` o `No cumple`. Si hay un pull request, espera a que esté fusionado: pide `/codepso:sdd-apply` otra vez cuando lo esté.
- **Qué apruebas:** nada. Si algo no se cumple, se corrige en Implement.
- **Qué se guarda:** el estado del change.

## 4. Close

Documenta el resultado y borra la planificación. Di «Cierra el change» o usa `/codepso:sdd-close`.

### Close change

- **Qué hace:** documenta cómo quedó el sistema, igual que en un trabajo grande.
- **Qué apruebas:** qué se escribe en `docs/knowledge/` y en el `CHANGELOG.md`, y la carpeta que se borra.
- **Qué se guarda:** esa documentación. La carpeta del change se borra.

## Cuando deja de ser sencillo

Si a mitad del trabajo una de las cuatro condiciones deja de cumplirse, Compass se detiene antes de hacer ese cambio, te explica cuál y te da dos opciones:

- **Pasarlo a trabajo grande.** El plan y lo que ya se programó se conservan, y el trabajo sigue desde Discover. También puedes pedirlo en cualquier momento: «Pasa este quick-change a completo».
- **Dejar fuera lo que lo complica.** Compass quita esa parte del plan, anota que se deja para después y te pide aprobar el plan corregido. Sigue siendo un quick-change.

Un trabajo grande no se puede convertir en sencillo.

## En un workspace

En un [workspace](workspace.md), un quick-change puede tocar varios proyectos, siempre que sumen cinco tareas como máximo. Fuera de un workspace, cada proyecto necesita su propio change.
