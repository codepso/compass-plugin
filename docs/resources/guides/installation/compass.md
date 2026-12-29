# Compass

Compass funciona en Claude y en Codex, en macOS y Windows. Se instala una sola vez por computadora.

## Instalar

En macOS, pega esta línea en la terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/compass-plugin/main/install.sh | sh
```

En Windows, pégala en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/compass-plugin/main/install.ps1 | iex
```

Si falta algún [requisito](requirements.md), te pregunta antes de instalarlo. Al terminar, cierra y vuelve a abrir Claude y Codex.

Si solo usas las apps de escritorio:

- **En macOS:** abre una vez la pestaña Code de Claude antes de instalar.
- **En Windows:** instala antes la herramienta de terminal, `claude` o `codex`.

## Comprobar

Escribe `/codepso:` en Claude o `$codepso:` en Codex. Si aparece `setup` en la lista, Compass está instalado.

## Actualizar

Pega otra vez la línea de instalación.

## Desinstalar

En macOS:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/compass-plugin/main/uninstall | sh
```

En Windows, en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/compass-plugin/main/uninstall | iex
```

Si solo tienes una de las dos herramientas, ignora el error de la otra. Tus proyectos no cambian.

## Qué sigue

Configura Compass en tu proyecto con [Quick start](../quick-start.md).
