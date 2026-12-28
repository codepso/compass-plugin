# Compass

Instala Codepso Compass en Claude Code o en Codex. Se hace una sola vez por computadora.

## Antes de empezar

- Instala los [requisitos](requirements.md), con tu nombre configurado en Git y la sesión iniciada en GitHub CLI.
- Claude Code o Codex.

## Instalar

Ejecuta en la terminal los comandos de la herramienta que uses. El primero le dice dónde está Compass y el segundo lo instala.

### En Claude Code

```sh
claude plugin marketplace add codepso/compass-plugin
```

```sh
claude plugin install codepso@codepso-compass
```

Así queda disponible en todos tus proyectos. Para cargarlo solo donde uses Compass, ejecuta este segundo comando desde la carpeta de cada proyecto, en lugar del anterior:

```sh
claude plugin install codepso@codepso-compass --scope local
```

### En Codex

```sh
codex plugin marketplace add codepso/compass-plugin
```

```sh
codex plugin add codepso@codepso-compass
```

## Comprobar que funciona

1. Cierra Claude Code o Codex, si estaba abierto, y ábrelo en tu proyecto.
2. Escribe `/codepso:` en Claude Code o `$codepso:` en Codex.

Si aparece una lista con `setup`, `sdd-start` y otras opciones, Compass está instalado.

## Qué sigue

Compass no cambia nada hasta que lo configuras en un proyecto. Sigue con [Quick start](../quick-start.md).
