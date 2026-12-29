# Itaka

Itaka, by Codepso, es un Spec-Driven Development (SDD) ligero: acuerdas qué se va a hacer, el agente lo construye y el proyecto queda documentado. Para trabajos sencillos, el Quick Change reemplaza toda la planificación por un solo plan.

Funciona como plugin en Claude Code y Codex, sin instalar un CLI, en macOS y Windows.

## Instalación

En macOS, pega esta línea en la terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/itaka/main/install.sh | sh
```

En Windows, pégala en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/itaka/main/install.ps1 | iex
```

Instala Itaka en Claude y en Codex, los que tengas, y pregunta antes de instalar los [requisitos](docs/resources/guides/installation/requirements.md) que falten. La misma línea sirve para actualizar.

Para comprobarlo o desinstalarlo, sigue la guía [Itaka](docs/resources/guides/installation/itaka.md).

## Guías

1. [Requirements](docs/resources/guides/installation/requirements.md) — lo que necesitas tener instalado.
2. [Itaka](docs/resources/guides/installation/itaka.md) — cómo instalar, actualizar y desinstalar Itaka.
3. [Quick start](docs/resources/guides/quick-start.md) — tu primer trabajo con Itaka, paso a paso.
4. [Guía de uso](docs/resources/guides/user-guide/index.md) — todo lo necesario para trabajar con Itaka, paso a paso y con diagramas.

## Cómo se comporta

- Itaka solo se aplica en los proyectos que tienen `.itaka/config.yaml`, según [Activation](plugins/itaka/knowledge/framework/activation.md). En los demás solo avisa si invocas una skill o nombras Itaka.
- Las etapas de SDD requieren la [base documental](plugins/itaka/knowledge/okf/rules.md#base-documental) y las entradas de cada etapa.
- Si `docs/` ya tiene documentos, Itaka lo avisa antes de escribir y no los mueve sin que lo pidas.
- Solo `setup` modifica los archivos de instrucciones de la raíz; las skills de OKF no los tocan.

## Skills

El [catálogo](plugins/itaka/skills/index.md) describe cada una.

## Compatibilidad

El plugin está preparado para Claude Code y Codex. Las pruebas automatizadas cubren estructura, enlaces y empaquetado; no prueban que un modelo seleccione y ejecute correctamente cada skill. Cursor y OpenCode no están probados.

## Licencia

Itaka se distribuye con licencia MIT, a nombre de Codepso.
