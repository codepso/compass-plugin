# Hacer un trabajo grande

Un trabajo grande es un **change completo**: algo que necesita aclarar dudas, dividirse en partes o tomar decisiones antes de programar. Por ejemplo, un módulo de referidos, o un campo nuevo que obliga a cambiar la base de datos.

Si el trabajo es pequeño y está claro, Compass te propone un [trabajo sencillo](quick-change.md).

## El camino completo

El trabajo tiene 4 **phases**, y cada phase se divide en **stages**. Cada phase es una skill: la pides una vez y Compass recorre sus stages en orden.

| Phase | Skill | Stages | Cuántas veces se hace |
| --- | --- | --- | --- |
| [1. Start](#1-start) | `/codepso:sdd-start` | Create → Discover → Releases | Una vez por change |
| [2. Propose](#2-propose) | `/codepso:sdd-propose` | Specify → Design → Tasks | Una vez por release |
| [3. Apply](#3-apply) | `/codepso:sdd-apply` | Implement → Verify | Una vez por release |
| [4. Close](#4-close) | `/codepso:sdd-close` | Close release → Close change | Una vez por release y, al final, una por el change |

Un change se divide en **releases**: partes que se pueden probar y publicar por separado. El change termina cuando todas sus releases están cerradas.

```mermaid
flowchart TD
    subgraph S["Phase 1: Start"]
        A["Create"] --> B["Discover"] --> C["Releases"]
    end
    C --> D
    subgraph P["Phase 2: Propose, por release"]
        D["Specify"] --> E["Design"] --> F["Tasks"]
    end
    F --> I
    subgraph Y["Phase 3: Apply, por release"]
        I["Implement"] --> V{"Verify"}
        V -- "No cumple" --> I
    end
    V -- "Cumple" --> R
    subgraph Z["Phase 4: Close"]
        R["Close release"] -- "Era la última" --> X["Close change"]
    end
    R -- "Quedan releases" --> D
    X --> K[("docs/knowledge/<br>y CHANGELOG.md")]
```

Al terminar una phase, Compass te dice cuál sigue y espera a que la pidas. Si te detienes a la mitad, pide la misma phase otra vez: continúa en el stage donde quedó.

## 1. Start

Crea el change, aclara las dudas y lo divide en releases. Di «Tengo un nuevo requerimiento» o usa `/codepso:sdd-start`.

### Create

- **Qué hace:** escucha tu idea, revisa si es un trabajo grande o [sencillo](quick-change.md), y propone un nombre y un objetivo.
- **Qué apruebas:** el nombre de la carpeta, el objetivo y el tipo de change, en una sola pregunta.
- **Qué se guarda:** la carpeta del change en `docs/changes/`.

### Discover

- **Qué hace:** pregunta lo que falta definir y, si hace falta, investiga. También adapta un plan que ya tenías.
- **Qué apruebas:** nada todavía. Solo respondes las preguntas.
- **Qué se guarda:** `discover.md`, con lo que se decidió y lo que quedó pendiente.

### Releases

- **Qué hace:** propone en qué partes se entrega el trabajo, en qué orden y de qué depende cada una.
- **Qué apruebas:** la lista de releases.
- **Qué se guarda:** una carpeta por release y el plan en el `overview.md` del change.

## 2. Propose

Acuerda qué debe cumplir una release, cómo se hará y sus tareas. Todavía no se programa nada. Di «Prepara la release» o usa `/codepso:sdd-propose`.

### Specify

- **Qué hace:** escribe las reglas que debe cumplir la release y los criterios que se comprobarán al final.
- **Qué apruebas:** esas reglas y criterios. Es el acuerdo más importante.
- **Qué se guarda:** `specification.md` de la release.

### Design

- **Qué hace:** decide cómo construirla y qué se deja para después. Sigue directo con Tasks; solo se detiene si hay una decisión que te toca a ti.
- **Qué apruebas:** nada todavía. Lo revisas junto con las tareas.
- **Qué se guarda:** `design.md`, si hay decisiones técnicas, y `debt.md`, con lo que se deja para después.

### Tasks

- **Qué hace:** prepara la lista de tareas, cada una con cómo se comprueba.
- **Qué apruebas:** las decisiones técnicas de Design y las tareas, juntas.
- **Qué se guarda:** `tasks.md` de la release.

## 3. Apply

Programa lo aprobado y comprueba que cumple. Di «Implementa la release» o usa `/codepso:sdd-apply`.

### Implement

- **Qué hace:** programa las tareas una por una y ejecuta las pruebas.
- **Qué apruebas:** si trabaja en una rama nueva o en la actual y, si es nueva, abrir el pull request. Los cambios de infraestructura o de servicios externos se confirman uno por uno.
- **Qué se guarda:** el código, con un commit por tarea.

### Verify

- **Qué hace:** comprueba cada criterio de Specify con el resultado real y lo muestra: `Cumple` o `No cumple`. Si hay un pull request, espera a que esté fusionado: pide `/codepso:sdd-apply` otra vez cuando lo esté.
- **Qué apruebas:** nada. Si algo no se cumple, Compass te dice a qué stage volver: Implement, Tasks o Design, según la causa.
- **Qué se guarda:** el estado de la release.

## 4. Close

Guarda lo que sigue siendo útil y borra la planificación. Di «Cierra la release» o usa `/codepso:sdd-close`.

### Close release

- **Qué hace:** pasa al change el resumen de la release y lo que quedó para después. Si quedan releases, sigue Propose con la siguiente.
- **Qué apruebas:** qué pasa al change y qué se borra.
- **Qué se guarda:** el resumen en los documentos del change. La carpeta de la release se borra.

### Close change

- **Qué hace:** después de cerrar la última release, documenta cómo quedó el sistema.
- **Qué apruebas:** qué se escribe en `docs/knowledge/` y en el `CHANGELOG.md`.
- **Qué se guarda:** esa documentación. La carpeta del change se borra.

El [Quick start](../quick-start.md) muestra estas phases con un ejemplo.

## Las ramas y los pull requests

Al empezar a programar, Compass pregunta si trabaja en una rama nueva o en la rama actual.

- **Rama nueva:** al terminar, Compass ofrece abrir un pull request. Verify empieza cuando el pull request está revisado y fusionado en la rama principal.
- **Rama actual:** los commits quedan en la rama principal, y Verify empieza cuando están subidos.

Los acuerdos de cada stage, como la especificación o las tareas, se guardan siempre con un commit en la rama principal.

Si el repositorio todavía no está en GitHub, Compass no pregunta por la rama: mira [Trabajar antes de tener el repositorio en GitHub](no-remote.md).

## Corregir algo ya aprobado

Si cambias de idea sobre algo que ya aprobaste, dilo con tus palabras. Por ejemplo: «El archivo debe incluir los últimos dos años, no uno». Compass te hace una pregunta para confirmar el ajuste y lo aplica en todos los documentos que lo mencionan.

## Qué queda al final

Cuando cierras el change, su carpeta se borra. Lo que sigue siendo útil queda en tu proyecto:

- **`docs/knowledge/`:** cómo funciona hoy lo que se construyó, sin historia.
- **`CHANGELOG.md`:** qué se entregó.
- **`docs/research/`:** las investigaciones que sirvan para otros trabajos, si apruebas moverlas.

Lo demás queda en el historial de git.

## Si tienes que parar

No pierdes nada: cada stage aprobado se guarda con su commit. Para retomar, escribe `/codepso:compass status`, que muestra en qué phase y stage está cada change, o `/codepso:compass next`, que propone el siguiente paso.
