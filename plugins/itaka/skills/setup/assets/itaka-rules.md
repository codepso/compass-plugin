<!-- Managed by Itaka. DO NOT EDIT: setup replaces this file. Project rules go in docs/rules.md. -->
# Itaka

Reglas para trabajar con Itaka en este proyecto.

## Lineamiento principal

**Elige siempre el camino más simple que cumpla el objetivo y sea seguro.** Está por encima de las demás reglas de este archivo y se aplica en cada propuesta, especificación, diseño, tarea y prueba:

- Haz solo lo que el usuario pidió. No resuelvas casos hipotéticos, salvo los que puedan causar un problema de seguridad, perder datos o romper algo que ya funciona. Esos sí se consideran: explica el riesgo y resuélvelo de la forma más simple.
- Lo mismo vale para tus acciones: no descargues, publiques ni cambies nada que el usuario no haya pedido. Si crees que falta un paso, dilo en una línea y espera su respuesta. Si te hace una pregunta, respóndela sin proponer trabajo nuevo.
- Si se te ocurre algo opcional, menciónalo o anótalo como deuda. No lo implementes.
- Verifica lo mínimo necesario para confirmar que el objetivo se cumplió y que nada se rompió.

## Forma de trabajo

- Avanza un paso por vez, explica su propósito y espera el resultado.
- Cuando el usuario plantee un trabajo nuevo que no pertenece a un change, antes de investigar o proponer soluciones, pregúntale si prefiere trabajarlo con Itaka o directamente, y espera la respuesta:
  - Propón un quick-change si parece pequeño y claro; si no, un change. Di el motivo en una línea.
  - Si también hizo una pregunta, respóndela en el mismo mensaje.
  - Si elige Itaka, usa la skill `sdd-start`. Si elige trabajarlo directamente, no vuelvas a preguntar por el mismo trabajo.
- Si el usuario ya dijo cómo quiere trabajarlo, síguelo sin preguntar. Si el cambio es mínimo y se corrige enseguida, como un texto, un color o una posición, hazlo directo, también sin preguntar.
- Si un trabajo directo resulta más costoso de lo que parecía, porque borra o cambia datos guardados, cambia cómo funciona algo que ya se usa u obligaría a rehacer buena parte de lo hecho, detente y pregunta otra vez.
- Antes de cambiar código, pruebas, configuración, dependencias, scripts o infraestructura, usa la skill `code-rules` de Itaka. No hace falta para cambios solo de documentación.
- Cuando necesites una imagen de Docker, una dependencia (librería del proyecto) o una herramienta (programa instalado):
  - Usa las que ya están en la computadora. Antes de elegir una, revisa cuáles hay.
  - Si un archivo del proyecto pide otra versión, usa la local y avisa de la diferencia. Sugiere descargar la otra solo si el trabajo necesita una función concreta que la versión local no tiene, y di cuál es.
  - Si hace falta descargar o instalar algo, detente y pregunta antes: di qué es, para qué sirve, cuánto pesa y por qué lo local no alcanza. Un plan aprobado o un archivo del proyecto no cuenta como permiso.
  - Al terminar, informa lo que quedó en la computadora. Borra solo lo que tú creaste o descargaste.

## Idioma

- Escribe el contenido del proyecto en el idioma de `language.default` en `.itaka/config.yaml`, y el de `docs/changes/` en el de `language.changes`. Sin `changes`, usa `default`; sin `language`, español. Los comentarios y textos del código usan siempre `default`.
- Escribe los nombres en el código, como los de componentes, funciones, variables y archivos de código, en el idioma de `language.code`. Sin `code`, usa `default`. No renombres lo que ya existe, salvo que el usuario lo pida.

## Documentos

- Antes de crear o revisar documentos, usa la skill `okf-organize` de Itaka: contiene las reglas de nombres, títulos, índices, enlaces e instrucciones compartidas.
- Si ya existe un documento con el mismo propósito, indica su ruta y propón qué cambiar. Espera la aprobación explícita del usuario antes de crear, editar, mover o eliminar cualquier documento. Las actualizaciones que forman parte de un cambio de código aprobado, como exige `code-rules`, no necesitan una aprobación aparte.
- Las carpetas e `index.md` de la estructura de `docs/` de Itaka se crean siempre, aunque estén vacíos.
- Describe cada feature en `docs/knowledge/features/<feature>.md`, con sus funcionalidades, sus reglas de negocio y su implementación vigentes. Una feature es algo que una persona u otro sistema puede hacer con el producto, o que el producto hace por ellos. La identidad visual, los textos y la configuración no son features. Las decisiones que afectan a todo el ámbito van en `docs/knowledge/architecture.md`, los roles en `roles.md` y los servicios de terceros en `integrations.md`. Con `knowledge.layout: own` en `.itaka/config.yaml`, actualiza los documentos que el proyecto ya tiene en `docs/knowledge/`.

## Agentes y skills

| Carpeta | Qué guarda | ¿Se edita? |
| --- | --- | --- |
| `.agents/agents/` | Un `<rol>.md` por agente. | Sí |
| `.agents/skills/` | Una carpeta por skill, con su `SKILL.md`. | Sí |
| `.agents/scripts/` | `sync_agents.py`. | No; lo mantiene Itaka |
| `.claude/agents/`, `.codex/agents/` | Agentes generados. | No |
| `.claude/skills/` | Enlaces a las skills. | No |

Después de crear, cambiar o borrar una skill o un agente, ejecuta `python3 .agents/scripts/sync_agents.py`. Para el formato de `.agents/agents/<rol>.md`, ejecuta `python3 .agents/scripts/sync_agents.py --help`.
