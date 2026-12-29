# Itaka

Itaka funciona en Claude y en Codex, en macOS y Windows. Se instala una sola vez por computadora.

## Instalar

En macOS, pega esta línea en la terminal:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/itaka/main/install.sh | sh
```

En Windows, pégala en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/itaka/main/install.ps1 | iex
```

Si falta algún [requisito](requirements.md), te pregunta antes de instalarlo. Al terminar, cierra y vuelve a abrir Claude y Codex.

Si solo usas las apps de escritorio:

- **En macOS:** abre una vez la pestaña Code de Claude antes de instalar.
- **En Windows:** instala antes la herramienta de terminal, `claude` o `codex`.

## Si tienes Compass

Itaka es el nuevo nombre de Codepso Compass, pero se instala como un plugin distinto. Quita Compass con esta línea, que sirve en macOS y en Windows, y después [instala Itaka](#instalar):

```sh
claude plugin marketplace remove codepso-compass; codex plugin remove codepso@codepso-compass; codex plugin marketplace remove codepso-compass
```

Si solo tienes una de las dos herramientas, ignora el error de la otra.

Después, pasa cada proyecto que ya usaba Compass con los pasos de la versión 0.2.6 del [changelog](../../../../CHANGELOG.md).

## Comprobar

Escribe `/itaka:` en Claude o `$itaka:` en Codex. Si aparece `setup` en la lista, Itaka está instalado.

## Actualizar

Pega otra vez la línea de instalación.

## Desinstalar

En macOS:

```sh
curl -fsSL https://raw.githubusercontent.com/codepso/itaka/main/uninstall | sh
```

En Windows, en PowerShell:

```powershell
irm https://raw.githubusercontent.com/codepso/itaka/main/uninstall | iex
```

Si solo tienes una de las dos herramientas, ignora el error de la otra. Tus proyectos no cambian.

## Qué sigue

Configura Itaka en tu proyecto con [Quick start](../quick-start.md).
