# Codepso Compass

Codepso Compass es un Spec-Driven Development (SDD) ligero: acuerdas qué se va a hacer, el agente lo construye y el proyecto queda documentado. Para trabajos sencillos, el Quick Change reemplaza toda la planificación por un solo plan.

Funciona como plugin en Claude Code y Codex, sin instalar un CLI.

## Instalación

Necesitas tener instalados los [requisitos](docs/resources/guides/installation/requirements.md).

En Claude Code:

```sh
claude plugin marketplace add codepso/compass-plugin
```

```sh
claude plugin install codepso@codepso-compass
```

En Codex:

```sh
codex plugin marketplace add codepso/compass-plugin
```

```sh
codex plugin add codepso@codepso-compass
```

Para comprobar que funciona, sigue la guía [Compass](docs/resources/guides/installation/compass.md#comprobar-que-funciona).

## Guías

1. [Requirements](docs/resources/guides/installation/requirements.md) — lo que necesitas tener instalado.
2. [Compass](docs/resources/guides/installation/compass.md) — cómo instalar Compass en Claude Code o Codex.
3. [Quick start](docs/resources/guides/quick-start.md) — tu primer trabajo con Compass, paso a paso.
4. [Guía de uso](docs/resources/guides/user-guide/index.md) — todo lo necesario para trabajar con Compass, paso a paso y con diagramas.

## Cómo se comporta

- Compass solo se aplica en los proyectos que tienen `.codepso/config.yaml`, según [Activation](plugins/codepso/knowledge/framework/activation.md). En los demás solo avisa si invocas una skill o nombras Compass.
- Las etapas de SDD requieren la [base documental](plugins/codepso/knowledge/okf/rules.md#base-documental) y las entradas de cada etapa.
- Si `docs/` ya tiene documentos, Compass lo avisa antes de escribir y no los mueve sin que lo pidas.
- Solo `setup` modifica los archivos de instrucciones de la raíz; las skills de OKF no los tocan.

## Skills

El [catálogo](plugins/codepso/skills/index.md) describe cada una.

## Compatibilidad

El plugin está preparado para Claude Code y Codex. Las pruebas automatizadas cubren estructura, enlaces y empaquetado; no prueban que un modelo seleccione y ejecute correctamente cada skill. Cursor y OpenCode no están probados.

## Licencia

Codepso Compass se distribuye con licencia MIT, a nombre de Codepso.
