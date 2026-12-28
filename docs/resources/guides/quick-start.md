# Quick start

Aprende a usar Codepso Compass siguiendo a Ana mientras agrega una función a su aplicación. Se lee en unos cinco minutos.

## Para qué sirve

Codepso Compass es un Spec-Driven Development (SDD) ligero: primero se acuerda qué se va a hacer y después se programa.

Sin Compass, le pides una función al agente y empieza a programar. Si entendió otra cosa, lo descubres al final. Y un mes después nadie recuerda por qué se hizo así.

Con Compass, el trabajo tiene tres momentos:

1. **Acordar:** el agente te pregunta, escribe lo que entendió y tú lo apruebas.
2. **Construir:** programa solo lo acordado y comprueba que funcione.
3. **Guardar:** deja explicado en tu proyecto cómo funciona lo nuevo.

Para trabajos sencillos, el [Quick Change](user-guide/quick-change.md) reemplaza toda la planificación por un solo plan.

## Antes de empezar

Necesitas:

- [Compass instalado](installation/compass.md) en Claude Code o Codex.
- Un proyecto nuevo o existente que sea un [repositorio de git](installation/requirements.md#crear-el-repositorio-del-proyecto).

Abre el proyecto y escribe `/codepso:setup`. Compass te dice qué va a agregar y te pide permiso. Tu código no cambia. Se hace una sola vez por proyecto.

## Las cuatro phases

El trabajo tiene 4 **phases**, y cada una se pide con un solo comando. Dentro de cada phase, Compass recorre sus **stages** en orden:

| Phase | Stages | Comando |
| --- | --- | --- |
| **1. Start** | Create → Discover → Releases | `/codepso:sdd-start` |
| **2. Propose** | Specify → Design → Tasks | `/codepso:sdd-propose` |
| **3. Apply** | Implement → Verify | `/codepso:sdd-apply` |
| **4. Close** | Close release → Close change | `/codepso:sdd-close` |

Cada phase se puede pedir de dos formas, y las dos hacen lo mismo:

- **Con tus palabras**, como le pides cualquier cosa al agente.
- **Con el comando**, que siempre activa la skill correcta. Úsalo si el agente empieza a programar sin preguntarte nada.

Los comandos de esta guía son los de Claude Code. En Codex empiezan con `$` en lugar de `/`: `$codepso:setup`.

## ¿No sabes qué pedir?

Escribe `/codepso:compass`. Muestra en qué está cada trabajo y lo que puedes hacer:

- `/codepso:compass status`: en qué está cada trabajo y qué sigue.
- `/codepso:compass next`: propone el siguiente paso y lo empieza cuando lo confirmas.
- `/codepso:compass new`: empieza algo nuevo. Puedes agregar tu idea: `/codepso:compass new descargar el historial de puntos`.
- `/codepso:compass help`: la ayuda, con la versión instalada y el enlace a las guías.

## 1. Start

Ana trabaja en una aplicación donde los usuarios ganan puntos. Muchos le piden descargar su historial.

- **Con tus palabras:** «Tengo un nuevo requerimiento: los usuarios quieren descargar su historial de puntos».
- **Con el comando:** `/codepso:sdd-start`

**Create: contar la idea.** Compass propone un nombre, `descargar-historial`, y resume el objetivo: que cada usuario pueda descargar su historial de puntos en un archivo. Ana lo aprueba.

Se crea la carpeta `docs/changes/descargar-historial/`, donde se guarda todo lo que acuerden. A este trabajo, de principio a fin, Compass lo llama **change**.

**Discover: aclarar las dudas.** Ana y Compass conversan sobre lo que falta definir:

> **Compass:** ¿En qué formato debe ser el archivo?
>
> **Ana:** CSV, para abrirlo en Excel.
>
> **Compass:** ¿Todo el historial o solo una parte?
>
> **Ana:** Solo el último año.

**Releases: dividir el trabajo.** Una **release** es una parte del trabajo que se puede probar y publicar por separado. Un trabajo grande tiene varias. El de Ana es pequeño, así que Compass propone una sola: «Descargar el historial en CSV». Ana la aprueba.

## 2. Propose

- **Con tus palabras:** «Prepara la release».
- **Con el comando:** `/codepso:sdd-propose`

**Specify: definir qué debe cumplir.** Compass escribe lo que debe cumplir la release:

- El archivo incluye solo los puntos del último año.
- Cada usuario descarga únicamente su propio historial.
- Si no tiene puntos, ve un mensaje en lugar de un archivo vacío.

Ana lo aprueba. Este es el acuerdo más importante: en Verify, Compass comprobará estos tres puntos.

**Design y Tasks: decidir cómo hacerlo.** Compass toma las decisiones técnicas, prepara la lista de tareas y muestra todo junto. Ana lo aprueba una sola vez.

Todavía no se ha programado nada, así que hasta aquí cambiar de idea es fácil.

## 3. Apply

- **Con tus palabras:** «Implementa la release».
- **Con el comando:** `/codepso:sdd-apply`

**Implement: programar.** Compass pregunta si trabaja en una rama nueva o en la actual. Ana elige una nueva. Compass programa las tareas una por una y, al terminar, ofrece abrir un pull request. El equipo de Ana lo revisa y lo fusiona.

**Verify: comprobar.** Con el pull request fusionado, Ana usa `/codepso:sdd-apply` otra vez. Compass revisa los tres puntos de Specify y muestra el resultado de cada uno: `Cumple` o `No cumple`. Si alguno no se cumple, indica a qué stage volver para corregirlo.

## 4. Close

- **Con tus palabras:** «Cierra la release».
- **Con el comando:** `/codepso:sdd-close`

**Close release y Close change.** Primero se cierra la release y, como era la única, después el change. En los dos casos, Compass muestra qué va a guardar y qué va a borrar, y espera la aprobación de Ana.

Al final, la carpeta `descargar-historial` ya no existe. Lo que sigue siendo útil quedó en `docs/knowledge/`: los usuarios pueden descargar su historial del último año en CSV, y solo el suyo. Quien llegue mañana al equipo lo encontrará ahí, y el agente también.

## Trabajos sencillos

Para algo pequeño, como mostrar un dato más en una ventana, no hace falta tanta planificación. Compass te propone un **quick-change**: un change que se acuerda en un solo plan.

Lo propone al contar tu idea, si se cumplen estas cuatro condiciones:

- No cambia nada que otra parte del sistema use.
- Es pequeño: cinco tareas como máximo.
- No queda nada por decidir.
- No toca la base de datos, los permisos, los pagos ni los servicios externos.

Compass te muestra en qué se basa y tú decides. Un quick-change usa las mismas phases, con menos stages:

1. **Start: Create.** Cuentas la idea, igual que Ana.
2. **Propose: Plan.** Compass sigue directo y escribe un solo plan, con qué debe cumplir y las tareas. Espera tu aprobación.
3. **Apply: Implement y Verify.** Di «Implementa el change» o usa `/codepso:sdd-apply`. Programa el plan y comprueba cada punto.
4. **Close: Close change.** Di «Cierra el change» o usa `/codepso:sdd-close`.

Si a mitad del trabajo aparece algo que ya no es sencillo, Compass se detiene y te da dos opciones:

- **Pasarlo a un change completo.** Conserva el plan y lo que ya programaste, y sigue desde Discover. También puedes pedirlo tú: «Pasa este quick-change a completo».
- **Dejar fuera lo que lo complica.** Apruebas el plan corregido y sigue siendo un quick-change.

## Si te pierdes

- **¿Quieres más detalle?** La [Guía de uso](user-guide/index.md) explica cada tipo de trabajo, los workspaces, la configuración y qué hacer si Compass se detiene.
- **¿Qué paso sigue?** Usa `/codepso:compass next`.
- **¿Algo no te convence?** Dilo con tus palabras. Compass corrige la propuesta antes de continuar.
- **¿Tienes que parar?** No pierdes nada. Compass guarda los acuerdos en Git y, cuando el repositorio está en GitHub, los sube para que tu equipo también los vea.
