# Rules

Reglas comunes a todas las phases de SDD.

## Configuración del proyecto

Cumple [Activation](../framework/activation.md). Después comprueba la [Base documental](../okf/rules.md#base-documental). Si falta algo, no continúes: indica qué falta y sugiere `/codepso:okf-create` en Claude o `$codepso:okf-create` en Codex, sin ejecutarlo por tu cuenta. Con la base completa, comprueba las entradas que pide el stage.

Si el change ya existe, lee su tipo en el `overview.md`. Con `**Type:** quick-change`, aplica [Stages del quick-change](#stages-del-quick-change).

Comprueba el [repositorio al día](../framework/git.md#repositorio-al-día) al empezar Start, Propose y Close. Haz el [commit de planificación](../framework/git.md#commits-de-planificación) al terminar cada stage, menos Design, cuyo commit se hace junto con el de Tasks. Implement y Verify siguen sus propios pasos de git al empezar.

## Phases y stages

SDD tiene 4 phases. Cada una es una skill y se divide en stages. Las instrucciones de cada stage están en su archivo.

| Phase | Stage | Qué hace | Cuándo se detiene |
| --- | --- | --- | --- |
| **1. Start** (`sdd-start`), una vez por change | [Create](../../skills/sdd-start/references/create.md) | Crea el change | Se aprueban el nombre, el objetivo y el tipo |
| | [Discover](../../skills/sdd-start/references/discover.md) | Aclara las dudas | Se responden preguntas |
| | [Releases](../../skills/sdd-start/references/releases.md) | Divide el trabajo en releases | Se aprueban las releases |
| **2. Propose** (`sdd-propose`), por release | [Specify](../../skills/sdd-propose/references/specify.md) | Define qué debe cumplir la release | Se aprueba la especificación |
| | [Design](../../skills/sdd-propose/references/design.md) | Decide cómo hacerlo | No se detiene |
| | [Tasks](../../skills/sdd-propose/references/tasks.md) | Prepara las tareas | Se aprueban Design y Tasks juntos |
| **3. Apply** (`sdd-apply`), por release | [Implement](../../skills/sdd-apply/references/implement.md) | Programa y prueba | Se elige la rama y, si es nueva, se aprueba el pull request |
| | [Verify](../../skills/sdd-apply/references/verify.md) | Comprueba cada criterio | No se detiene: se muestra el resultado |
| **4. Close** (`sdd-close`) | [Close release](../../skills/sdd-close/references/close-release.md) | Cierra la release | Se aprueba el cierre |
| | [Close change](../../skills/sdd-close/references/close-change.md) | Cierra el change, después de la última release | Se aprueba el cierre |

No pidas otras aprobaciones. Si tienes una duda que cambia el resultado, pregunta. Los cambios de infraestructura o servicios externos se confirman paso a paso, según [Implement infrastructure](../../skills/sdd-apply/references/implement-infrastructure.md).

Un [quick-change](#stages-del-quick-change) usa las mismas phases, con menos stages.

### Stage que toca

Las skills de phase empiezan siempre así, salvo cuando se crea un change nuevo:

1. Ejecuta el comando siguiente. Agrega el nombre del change si el usuario lo indicó o si ya se sabe cuál es.

   ```sh
   python3 <carpeta de la skill compass>/scripts/compass.py --root <proyecto> next <change>
   ```

2. Si responde con una lista de changes, pregunta cuál y repite el comando con su nombre. Si muestra un error, infórmalo y detente.
3. La respuesta nombra la phase, el stage, la release si la hay, y la skill. Si la skill es la que se está usando, abre solo el archivo de ese stage y síguelo. Si es otra, informa qué stage toca y con qué skill, y detente.
4. Si el usuario nombra una release distinta a la de la respuesta, usa esa: lee su fila en la tabla del `overview.md` y comprueba el [stage anterior](#stage-anterior).
5. Al terminar el stage, sigue con el siguiente de la misma phase, sin que el usuario lo pida. Detente solo donde indica la tabla de phases.
6. Al terminar la phase, informa el resultado y qué phase sigue, con su skill. No la empieces hasta que el usuario lo pida.

## Change y release

Un change es una modificación del sistema con un objetivo, de cualquier tamaño: desde cambiar el color de un botón hasta un sistema de pagos. Se entrega en una o varias releases, y cada release recorre los stages de Specify a Close release. Un [quick-change](#quick-change) no tiene releases. Dentro de una release, el trabajo se describe como tareas y commits, no como changes.

## Quick-change

Un change sencillo que se acuerda en un solo plan, sin releases. Un change es un quick-change solo si cumple estas cuatro reglas:

| Regla | Qué se comprueba |
| --- | --- |
| 1. No afecta a otros | No quita, renombra ni cambia algo que otra parte del sistema usa, como un endpoint, un campo o una función compartida. Agregar sí se puede. |
| 2. Es pequeño | Da un solo resultado y tiene 5 tareas como máximo, sumando todos los proyectos. |
| 3. Está claro | No queda ninguna decisión pendiente. |
| 4. No es delicado | No cambia la estructura de la base de datos ni los datos guardados, quién puede ver o hacer algo, los pagos, los servicios externos ni la infraestructura. |

Comprueba las reglas en el código y muestra en qué te basas, como «Nadie más usa este campo». Si no puedes comprobar una, cuenta como no cumplida. Si alguna no se cumple, di cuál y propón el change completo; el usuario decide.

Por ejemplo:

| Trabajo | Tipo | Motivo |
| --- | --- | --- |
| Mostrar el apellido, que ya está guardado, en el endpoint y en la web | Quick-change | Cumple las cuatro |
| Mostrar el apellido, pero hay que crear la columna | Completo | No cumple la 4 |
| Cambiar `nombre` por `nombreCompleto` en el endpoint | Completo | No cumple la 1 |
| Crear un módulo de referidos | Completo | No cumple la 2 |

En un [workspace](../okf/directory-structure/workspace.md), un quick-change puede tocar varios proyectos. Los proyectos que no están en un workspace necesitan un change cada uno.

### Stages del quick-change

La línea `**Type:** quick-change` del `overview.md` indica el tipo. Un change sin esa línea es completo. Un quick-change reemplaza toda la planificación por un solo plan:

| Phase | Stage | Qué hace | Cuándo se detiene |
| --- | --- | --- | --- |
| **1. Start** (`sdd-start`) | [Create](../../skills/sdd-start/references/create.md) | Crea el change | Se aprueban el nombre, el objetivo y el tipo |
| **2. Propose** (`sdd-propose`) | [Plan](../../skills/sdd-propose/references/plan.md) | Escribe qué debe cumplir, cómo y las tareas | Se aprueba el plan |
| **3. Apply** (`sdd-apply`) | [Implement](../../skills/sdd-apply/references/implement-quick-change.md) | Programa y prueba | Se elige la rama y, si es nueva, se aprueba el pull request |
| | [Verify](../../skills/sdd-apply/references/verify-quick-change.md) | Comprueba cada punto del plan | No se detiene: se muestra el resultado |
| **4. Close** (`sdd-close`) | [Close change](../../skills/sdd-close/references/close-quick-change.md) | Cierra el change | Se aprueba el cierre |

Después de Create, sigue con Plan sin que el usuario lo pida.

`Stage` y `Stage Status`, en el `overview.md`, muestran el stage actual. Al empezar un stage, registra su nombre en `Stage` y `En progreso` en `Stage Status`. Al cumplir su resultado, marca `Terminado`.

Si el usuario pide un stage que el quick-change no tiene, como Specify, no lo sigas: indica el que toca. La excepción es Discover, para pasarlo a completo. Las reglas de releases de este documento no se aplican a un quick-change.

### Cuando deja de ser sencillo

Si una de las cuatro reglas deja de cumplirse, detente antes de hacer ese cambio, di cuál y por qué, y pregunta al usuario qué prefiere:

- **Pasarlo a completo.** Sigue [Convert quick-change](../../skills/sdd-start/references/convert-quick-change.md). El usuario también puede pedirlo en cualquier momento, aunque se cumplan las cuatro reglas.
- **Dejar fuera lo que lo complica.** Quita ese trabajo de `plan.md`, ajusta el objetivo del `overview.md` si lo nombra, y anótalo en `Decisiones técnicas` como `Se deja para después: <qué y por qué>`. Comprueba el plan con `check_plan.py` de [Plan](../../skills/sdd-propose/references/plan.md) y pide que lo aprueben otra vez antes de continuar.

Un change completo no se convierte en quick-change. Si el usuario lo pide, explícalo y no cambies nada.

## Revisión de Changes

Comprueba que los índices permitan llegar al overview, a la deuda, la especificación, el diseño y el changelog del change, a las subcarpetas, a cada release y a sus documentos.

Para revisar nombres y dependencias, aplica las [reglas de Releases](../../skills/sdd-start/references/releases.md#reglas). Para revisar la deuda, aplica [Deuda por release](#deuda-por-release).

## Stage anterior

Antes de empezar un stage de una release, comprueba en la tabla del `overview.md` que tenga `Stage Status` = `Terminado` en el stage anterior, o que ya esté en este si se retoma. Si no, detente e indica cuál falta completar.

## Corrección de lo aprobado

Si un ajuste cambia un documento ya aprobado, como la especificación o el diseño, la release no regresa a ese stage. Explica en una sola pregunta qué cambia y en qué documentos. Con la aprobación, corrige en el mismo paso ese documento y los que dependen de él, para que no se contradigan, y sigue en el stage actual. Git conserva el registro de cada corrección.

Por ejemplo, si en Tasks se decide quitar un requisito, se corrigen a la vez la especificación, el diseño y las tareas, y la release sigue en Tasks.

## Seguimiento del change

`Stage` y `Stage Status`, debajo de `Change` en el `overview.md`, muestran el stage actual del change antes de sus releases: Discover o Releases. `Stage Status` usa `En progreso` y `Terminado`. La phase no se escribe: se deduce del stage. El stage siguiente tampoco: con `Terminado` toca el siguiente y con `En progreso` se continúa el mismo.

1. [Create](../../skills/sdd-start/references/create.md) abre el change con `Discover` y `En progreso`: abrirlo es el comienzo de Discover.
2. Al empezar Releases, o Discover si no está ya en curso, registra su nombre en `Stage` y marca `Stage Status` como `En progreso`. Cuando el stage cumpla su resultado y se apliquen los cambios aprobados, márcalo como `Terminado`.
3. Con Releases en `Terminado`, el avance de cada release sigue en la tabla, según [Seguimiento de releases](#seguimiento-de-releases). Si Releases se vuelve a ejecutar, aplica el punto 2.

## Seguimiento de releases

`Release Status` indica si la release está abierta o terminada. `Stage` muestra el stage más reciente de esa release y `Stage Status` indica si sigue en curso o terminó. Ambos estados usan `En progreso` y `Terminado`.

1. Cuando Releases crea una release aprobada, registra `En progreso` en `Release Status`, `Releases` en `Stage` y `Terminado` en `Stage Status`.
2. Al empezar Specify, Design, Tasks, Implement, Verify o Close release, registra su nombre en `Stage` y marca `Stage Status` como `En progreso`. Cuando el stage cumpla su resultado y se apliquen los cambios aprobados, marca `Stage Status` como `Terminado`. Design termina al guardar su borrador, porque se aprueba con Tasks. Conserva ese stage en la tabla hasta que empiece otro.
3. Cuando Close release cierra la release, marca ambos estados como `Terminado`. Una release cerrada no se reabre: si hace falta otro cambio, se crea una release nueva con [Releases](../../skills/sdd-start/references/releases.md).

Incluye la edición del overview en el plan de cambios cuando el stage requiera aprobación. En una solicitud de solo lectura, comunica el avance en la respuesta.

## Deuda por release

La deuda es trabajo relevante que se decidió dejar para después. En Design, registra en el `debt.md` de la release las decisiones de posponer que llegan del plan o de Specify y las que se acuerdan al revisar el diseño. Revisa estas decisiones incluso si la release no necesita un `design.md`.

- **Deuda de producto.** Un caso que se decidió cubrir más adelante. Anota qué podría ocurrir, qué tan probable es y a quién o a qué afectaría.
- **Deuda de diseño.** Una mejora técnica que se decidió hacer más adelante. Anota qué mejora se pospone.

En ambos casos, explica por qué se deja para después, qué consecuencia tiene esperar y cuándo se revisará la decisión. Si todavía falta decidir, conserva la pregunta abierta. Si el mismo pendiente afecta a varias releases, regístralo en la que lo originó y enlázalo desde las demás. Cuando la release de origen se cierra, esos enlaces pasan a apuntar al `debt.md` del change.

Al cerrar la release, [Close release](../../skills/sdd-close/references/close-release.md) copia su deuda al `debt.md` del change.
