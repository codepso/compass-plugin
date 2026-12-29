"""Instala o actualiza Codepso Compass en Claude y Codex.

Lo ejecutan install.sh, en macOS, e install.ps1, en Windows, cuando los requisitos están listos. Se puede repetir:
instala lo que falte y no cambia lo que ya está al día.
"""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

PUBLIC = 'codepso/compass-plugin'
URL = f'https://github.com/{PUBLIC}.git'
MARKETPLACE = 'codepso-compass'
PLUGIN = f'codepso@{MARKETPLACE}'
GUIDES = f'https://github.com/{PUBLIC}/blob/main/docs/resources/guides'
APPS = (Path('/Applications'), Path.home()/'Applications')
CLAUDE_COPIES = Path.home()/'Library/Application Support/Claude/claude-code'
CODEX_IN_APP = 'ChatGPT.app/Contents/Resources/codex-cli/bin/codex'


class InstallError(Exception):
    pass


def run(*args, wait=300):
    """Output of a command, run in an empty folder.

    Claude reads and changes the .claude/ of the current folder as a project:
    neither the user's project nor the home folder can be used.
    """
    try:
        with tempfile.TemporaryDirectory() as folder:
            result = subprocess.run([str(a) for a in args], cwd=folder, stdin=subprocess.DEVNULL,
                                    capture_output=True, text=True, encoding='utf-8', errors='replace',
                                    timeout=wait, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
    except subprocess.TimeoutExpired as error:
        raise InstallError(f'no respondió en {wait} segundos') from error
    except OSError as error:
        raise InstallError(str(error)) from error
    if result.returncode:
        detail = result.stderr.strip() or result.stdout.strip() or f'falló {" ".join(map(str, args))}'
        raise InstallError(detail.splitlines()[-1])
    return result.stdout


class Tool:
    """Shared procedure; each subclass knows the commands of its tool."""

    wait = 300

    def __init__(self, command):
        self.command = command

    def read(self, *args):
        try:
            return json.loads(run(self.command, 'plugin', *args, '--json', wait=self.wait))
        except ValueError as error:
            raise InstallError(f'no se pudo leer la respuesta de {self.name}; actualízalo y repite') from error

    def plugin(self, *args):
        return run(self.command, 'plugin', *args, wait=self.wait)

    def latest(self):
        """Version in the catalog that the tool has just downloaded."""
        _, folder = self.origin()
        try:
            return json.loads((Path(folder)/'plugins/codepso/plugin.json').read_text(encoding='utf-8'))['version']
        except (OSError, TypeError, ValueError, KeyError) as error:
            raise InstallError('no se pudo leer la versión del catálogo descargado') from error

    def catalog(self):
        """Add or refresh the public catalog; return its version of Compass."""
        if self.origin()[0] == URL:
            self.refresh()
        else:
            self.plugin('marketplace', 'add', URL)
        return self.latest()

    def install(self):
        """Leave Compass in its latest public version; return what was done."""
        before = self.installed()
        latest = self.catalog()
        if before == latest:
            return f'Compass {latest} ya estaba al día'
        self.update(before)
        if self.installed() != latest:
            raise InstallError(f'Compass no quedó en la versión {latest}')
        return f'Compass actualizado de {before} a {latest}' if before else f'Compass {latest} instalado'


class Claude(Tool):
    name = 'Claude'

    def origin(self):
        for entry in self.read('marketplace', 'list'):
            if entry.get('name') == MARKETPLACE:
                return entry.get('url'), entry.get('installLocation')
        return None, None

    def installed(self):
        for entry in self.read('list'):
            if entry.get('id') == PLUGIN and entry.get('scope') == 'user':
                return entry.get('version')
        return None

    def refresh(self):
        self.plugin('marketplace', 'update', MARKETPLACE)

    def update(self, before):
        self.plugin('update' if before else 'install', PLUGIN, '--scope', 'user')


class Codex(Tool):
    name = 'Codex'
    wait = 30

    def origin(self):
        for entry in self.read('marketplace', 'list').get('marketplaces', []):
            if entry.get('name') == MARKETPLACE:
                return (entry.get('marketplaceSource') or {}).get('source'), entry.get('root')
        return None, None

    def refresh(self):
        self.plugin('marketplace', 'upgrade', MARKETPLACE)

    def install(self):
        # Sin consultar "plugin list": con la sesión iniciada busca en internet y puede no responder.
        latest = self.catalog()
        self.plugin('add', PLUGIN)
        return f'Compass {latest} instalado'


def find_claude():
    """Command of Claude Code: the one in the terminal or the newest copy of the app."""
    found = shutil.which('claude')
    if found:
        return found
    number = lambda path: [int(n) for n in re.findall(r'\d+', path.relative_to(CLAUDE_COPIES).parts[0])]
    copies = [p for p in CLAUDE_COPIES.glob('*/**/claude.app/Contents/MacOS/claude') if p.is_file()]
    return max(copies, key=number, default=None)


def find_codex():
    """Command of Codex: the one in the terminal or the one inside the ChatGPT app."""
    return shutil.which('codex') or next((p/CODEX_IN_APP for p in APPS if (p/CODEX_IN_APP).is_file()), None)


def main():
    tools = [kind(command) for kind, command in ((Claude, find_claude()), (Codex, find_codex())) if command]
    if not tools:
        print('Error: no se encontró Claude ni Codex. Instala al menos uno y repite:\n'
              '- Claude: https://claude.com/claude-code\n- Codex: https://developers.openai.com/codex',
              file=sys.stderr)
        return 1
    failed = False
    for tool in tools:
        print(f'{tool.name}: comprobando Compass…', flush=True)
        try:
            print(f'{tool.name}: {tool.install()}.', flush=True)
        except InstallError as error:
            failed = True
            print(f'Error en {tool.name}: {error}', file=sys.stderr, flush=True)
    if failed:
        print(f'La instalación no terminó. Corrige lo indicado y repite. Guía: {GUIDES}/installation/compass.md',
              file=sys.stderr)
        return 1
    print(f'\nListo. Cierra y vuelve a abrir Claude y Codex. Después, sigue con Quick start: {GUIDES}/quick-start.md')
    return 0


if __name__ == '__main__':
    sys.exit(main())
