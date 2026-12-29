# Changelog

Cambios de cada versión de Codepso Compass, de la más reciente a la más antigua.

## 0.2.5 - 2026-12-29

### Añadido

- La guía [Compass](docs/resources/guides/installation/compass.md#desinstalar) explica cómo desinstalarlo con un solo comando, y es más corta: ya no incluye los pasos para instalar a mano.

### Corregido

- El instalador ya no se queda esperando en Codex: instala Compass sin pedirle antes su lista de plugins. Si Codex no responde en 30 segundos, muestra un error.

## 0.2.4 - 2026-12-29

### Cambiado

- Si la carpeta del proyecto todavía no es un repositorio de Git, `setup` ofrece crearlo con `git init` y continúa, en lugar de detenerse.

## 0.2.3 - 2026-12-28

### Añadido

- Instalador para macOS y Windows: una sola línea en la terminal instala o actualiza Compass en Claude y en Codex, en macOS también con sus apps, y ofrece instalar los requisitos que falten. La guía [Compass](docs/resources/guides/installation/compass.md) explica cómo usarlo y cómo actualizar.
- `.codepso/rules.md` empieza con el lineamiento principal de Compass: elegir siempre el camino más simple que cumpla el objetivo y sea seguro. Un proyecto ya configurado lo recibe al ejecutar otra vez `setup`.

### Corregido

- La guía [Requirements](docs/resources/guides/installation/requirements.md) instala en macOS un Python que se puede usar con `python3`.

## 0.2.2 - 2026-12-28

### Añadido

- Repositorio público [codepso/compass-plugin](https://github.com/codepso/compass-plugin), con el plugin, sus guías y la licencia MIT. Para instalar Compass ya no hace falta acceso a un repositorio privado.

### Cambiado

- Los enlaces del plugin a sus guías abren el repositorio público.
- El ejemplo de workspace usa `github.com/<organización>/…` en lugar de una cuenta concreta.
- Las [reglas de Compass](plugins/codepso/skills/setup/assets/compass-rules.md) piden preguntar, al plantear un trabajo nuevo y antes de investigar, si se prefiere trabajarlo con Compass o directamente. Compass propone un change o, si parece pequeño y claro, un quick-change. Los cambios mínimos se hacen sin preguntar. El bloque de Compass del `AGENTS.md` raíz lo recuerda, porque es lo primero que lee el agente.
- `setup` actualiza el bloque de Compass del `AGENTS.md` raíz si cambió la plantilla. Para recibir la regla nueva en un proyecto ya configurado, ejecuta otra vez `setup`. Si el proyecto no está en español, borra antes ese bloque, de `BEGIN:codepso-compass` a `END:codepso-compass`: `setup` lo escribe y lo traduce de nuevo.
- `sdd-start` no vuelve a preguntar el tipo de change si el usuario ya lo eligió, salvo que eligiera un quick-change que no cumple sus reglas.
