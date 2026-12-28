# Compass

Instala Codepso Compass en Claude Code y en Codex, con la terminal o solo con sus apps de escritorio. Se hace una sola vez por computadora.

## Instalar

En macOS, pega esta línea en la terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/compass-plugin/main/install.sh | sh
```

En Windows, pégala en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/compass-plugin/main/install.ps1 | iex
```

El instalador:

1. Comprueba los [requisitos](requirements.md). Si falta alguno, muestra cuál, pregunta y lo instala con Homebrew en macOS o con `winget` en Windows.
2. Si GitHub CLI no tiene una sesión, te ofrece iniciarla en el navegador.
3. Instala Compass en Claude y en Codex, los que tengas.

Si después instalas la otra herramienta, repite la línea: completa lo que falta y no cambia lo que ya está al día.

- **Solo tienes la app de Claude, en macOS:** abre una vez la pestaña Code antes de instalar, para que descargue su copia de Claude Code.
- **Solo tienes las apps, en Windows:** instala también la herramienta de terminal, `claude` o `codex`.

## Instalar a mano

Si prefieres no usar el instalador, instala antes los [requisitos](requirements.md), con la sesión iniciada en GitHub CLI. Después, ejecuta en la terminal los comandos de la herramienta que uses: el primero le dice dónde está Compass y el segundo lo instala.

### En Claude Code

```sh
claude plugin marketplace add https://github.com/codepso/compass-plugin.git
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

## Actualizar

Repite la línea de instalación. A mano, en Claude Code hacen falta los dos comandos, en este orden:

```sh
claude plugin marketplace update codepso-compass
```

```sh
claude plugin update codepso@codepso-compass
```

En Codex basta con uno:

```sh
codex plugin marketplace upgrade codepso-compass
```

Después, cierra y vuelve a abrir la herramienta.

Claude Code puede actualizarlo solo, pero viene desactivado. Para activarlo, escribe `/plugin`, entra en **Marketplaces**, elige `codepso-compass` y activa la actualización automática.

Si una versión cambia las reglas de tus proyectos, el [changelog](../../../../CHANGELOG.md) indica cuándo ejecutar otra vez `setup`.

## Qué sigue

Compass no cambia nada hasta que lo configuras en un proyecto. Sigue con [Quick start](../quick-start.md).
