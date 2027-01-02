# Changelog

Cambios de cada versión de Itaka, de la más reciente a la más antigua.

## 0.2.12 - 2027-01-01

### Cambiado

- Itaka define qué es una feature: algo que una persona u otro sistema puede hacer con el producto, o que el producto hace por ellos. La identidad visual, los textos, la configuración y la preparación de un entorno no lo son, así que [cerrar un change](plugins/itaka/skills/sdd-close/references/close-change.md) que solo cambia eso ya no crea una en `docs/knowledge/features/`. También lo dicen las [reglas de Itaka](plugins/itaka/skills/setup/assets/itaka-rules.md), que un proyecto ya configurado recibe al ejecutar otra vez `setup`.

## 0.2.11 - 2027-01-01

### Cambiado

- `docs/automation/` es solo para agentes y prompts. Un documento que le explica algo a una persona es una guía y va en `docs/resources/guides/`, aunque un agente ejecute los pasos. Lo aclaran la [ubicación de documentos](plugins/itaka/knowledge/okf/directory-structure/base.md#ubicación-de-documentos) y la [plantilla de reglas](plugins/itaka/skills/setup/assets/project-rules.md) del proyecto. Un proyecto ya configurado conserva su `docs/rules.md`: cambia a mano la fila «Automatización».

## 0.2.10 - 2026-12-31

### Cambiado

- El bloque que `setup` agrega al `AGENTS.md` raíz, según su [plantilla](plugins/itaka/skills/setup/assets/root-agents-template.md), aclara cuándo no preguntar si un trabajo se hace con Itaka o directamente: si pertenece a un change, si el usuario ya dijo cómo quiere trabajarlo o si el cambio es mínimo. Un proyecto en español ya configurado lo recibe al ejecutar otra vez `setup`; en otro idioma, el bloque está traducido y hay que actualizarlo a mano.

## 0.2.9 - 2026-12-31

### Añadido

- `language.code` en `.itaka/config.yaml` define el idioma de los nombres en el código, como los de componentes, funciones, variables y archivos de código, separado del de los documentos, comentarios y textos. `setup` siempre lo escribe: propone el que ya usa el código o, si no hay código, `en`. Sin el campo, los nombres siguen en `default`. Un proyecto ya configurado lo recibe al ejecutar otra vez `setup`; las versiones anteriores de Itaka no admiten el campo, así que antes todo el equipo debe actualizar el plugin.

## 0.2.8 - 2026-12-29

### Cambiado

- Las [reglas de Itaka](plugins/itaka/skills/setup/assets/itaka-rules.md) piden no descargar, publicar ni cambiar nada que el usuario no haya pedido, y aclaran que la regla de descargas vale para imágenes de Docker, dependencias y herramientas. Un proyecto ya configurado las recibe al ejecutar otra vez `setup`.

## 0.2.7 - 2026-12-29

### Cambiado

- Las [reglas de Itaka](plugins/itaka/skills/setup/assets/itaka-rules.md) piden usar las imágenes, dependencias y herramientas que ya están en la computadora, y preguntar antes de descargar o instalar algo. Un proyecto ya configurado las recibe al ejecutar otra vez `setup`.

## 0.2.6 - 2026-12-29

### Cambios que rompen

- Codepso Compass se llama ahora **Itaka**. El autor sigue siendo Codepso.
- Los comandos empiezan con `itaka:` en lugar de `codepso:`. `codepso:compass` se llama ahora `itaka:go`, con las mismas opciones; los demás conservan su nombre.
- La carpeta de cada proyecto es `.itaka/` en lugar de `.codepso/`. Itaka no lee la anterior.
- El plugin se instala como `itaka@codepso`, desde `codepso/itaka`. Es un plugin distinto: instalarlo no actualiza ni quita Compass. La guía [Itaka](docs/resources/guides/installation/itaka.md#si-tienes-compass) explica cómo hacer el cambio.

Para pasar un proyecto que ya usa Compass:

1. Cambia el nombre de la carpeta `.codepso/` a `.itaka/`.
2. En `AGENTS.md` y, en un workspace, en `docs/catalog.md`, cambia `codepso-compass` por `itaka` en las marcas `BEGIN` y `END`.
3. Ejecuta `/itaka:setup` en Claude o `$itaka:setup` en Codex, que actualiza las reglas y sus enlaces.
4. Cambia las demás menciones a `.codepso/` y a los comandos `codepso:` en tus documentos.

## 0.2.5 - 2026-12-29

### Añadido

- La guía [Compass](docs/resources/guides/installation/itaka.md#desinstalar) explica cómo desinstalarlo con un solo comando, y es más corta: ya no incluye los pasos para instalar a mano.

### Corregido

- El instalador ya no se queda esperando en Codex: instala Compass sin pedirle antes su lista de plugins. Si Codex no responde en 30 segundos, muestra un error.

## 0.2.4 - 2026-12-29

### Cambiado

- Si la carpeta del proyecto todavía no es un repositorio de Git, `setup` ofrece crearlo con `git init` y continúa, en lugar de detenerse.

## 0.2.3 - 2026-12-28

### Añadido

- Instalador para macOS y Windows: una sola línea en la terminal instala o actualiza Compass en Claude y en Codex, en macOS también con sus apps, y ofrece instalar los requisitos que falten. La guía [Compass](docs/resources/guides/installation/itaka.md) explica cómo usarlo y cómo actualizar.
- `.codepso/rules.md` empieza con el lineamiento principal de Compass: elegir siempre el camino más simple que cumpla el objetivo y sea seguro. Un proyecto ya configurado lo recibe al ejecutar otra vez `setup`.

### Corregido

- La guía [Requirements](docs/resources/guides/installation/requirements.md) instala en macOS un Python que se puede usar con `python3`.

## 0.2.2 - 2026-12-28

### Añadido

- Repositorio público [codepso/compass-plugin](https://github.com/codepso/compass-plugin), con el plugin, sus guías y la licencia MIT. Para instalar Compass ya no hace falta acceso a un repositorio privado.

### Cambiado

- Los enlaces del plugin a sus guías abren el repositorio público.
- El ejemplo de workspace usa `github.com/<organización>/…` en lugar de una cuenta concreta.
- Las [reglas de Compass](plugins/itaka/skills/setup/assets/itaka-rules.md) piden preguntar, al plantear un trabajo nuevo y antes de investigar, si se prefiere trabajarlo con Compass o directamente. Compass propone un change o, si parece pequeño y claro, un quick-change. Los cambios mínimos se hacen sin preguntar. El bloque de Compass del `AGENTS.md` raíz lo recuerda, porque es lo primero que lee el agente.
- `setup` actualiza el bloque de Compass del `AGENTS.md` raíz si cambió la plantilla. Para recibir la regla nueva en un proyecto ya configurado, ejecuta otra vez `setup`. Si el proyecto no está en español, borra antes ese bloque, de `BEGIN:codepso-compass` a `END:codepso-compass`: `setup` lo escribe y lo traduce de nuevo.
- `sdd-start` no vuelve a preguntar el tipo de change si el usuario ya lo eligió, salvo que eligiera un quick-change que no cumple sus reglas.
