"""Comprueba que un change autorizado en un proyecto migrado no toque archivos compartidos.

Uso: python3 check_shared.py --root <proyecto> --change <carpeta>

Solo actúa si el overview.md del change tiene la línea **Workspace:**. Compara los archivos que
cambiaron desde el commit que agregó esa línea, con y sin commit, con la lista shared de la
sección workspace de .codepso/config.yaml, que usa patrones como los de .gitignore. Si alguno
coincide, termina con error. Lee config.yaml con setup.py. No escribe nada.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]
LINE = '**Workspace:**'


class SharedError(Exception):
    pass


def shared(root):
    """Patrones de la lista shared del proyecto."""
    spec = importlib.util.spec_from_file_location('codepso_setup', SKILLS/'setup/scripts/setup.py')
    setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(setup)
    path = root/'.codepso/config.yaml'
    if not path.is_file():
        return []
    try:
        section = setup.parse(path.read_text(encoding='utf-8')).get('workspace')
    except setup.SetupError as error:
        raise SharedError(str(error)) from None
    return list((section or {}).get('shared') or []) if isinstance(section, dict) else []


def pattern(text):
    """Expresión regular de un patrón como los de .gitignore."""
    text = text.strip()
    directory = text.endswith('/')
    text = text.strip('/')
    anchored = '/' in text
    parts, index = [], 0
    while index < len(text):
        if text.startswith('**', index):
            parts.append('.*')
            index += 2
            if text.startswith('/', index):
                parts[-1] = '(?:.*/)?'
                index += 1
        elif text[index] == '*':
            parts.append('[^/]*')
            index += 1
        elif text[index] == '?':
            parts.append('[^/]')
            index += 1
        else:
            parts.append(re.escape(text[index]))
            index += 1
    body = ''.join(parts)
    prefix = '' if anchored else '(?:.*/)?'
    # Un patrón también cubre todo lo que está dentro de la carpeta que nombra.
    return re.compile(f'^{prefix}{body}' + ('/.*$' if directory else '(?:/.*)?$'))


def git(root, *args):
    try:
        result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, encoding='utf-8')
    except OSError:
        raise SharedError('no se encontró git') from None
    if result.returncode != 0:
        raise SharedError(f'git {" ".join(args)}: {result.stderr.strip()}')
    return result.stdout


def changed(root, overview):
    """Archivos cambiados desde el commit que agregó la línea Workspace, con y sin commit."""
    relative = overview.relative_to(root).as_posix()
    commits = git(root, 'log', '--format=%H', '-S', LINE, '--', relative).split()
    base = commits[-1] if commits else 'HEAD'
    files = set(git(root, 'diff', '--name-only', base).split('\n'))
    files |= set(git(root, 'ls-files', '--others', '--exclude-standard').split('\n'))
    return sorted(item for item in files if item)


def check(root, change):
    """Archivos compartidos que tocó el change; [] si no hay ninguno o no es una excepción."""
    root = Path(root).resolve()
    overview = root/'docs/changes'/change/'overview.md'
    if not overview.is_file():
        raise SharedError(f'no existe docs/changes/{change}/overview.md')
    if not any(line.startswith(LINE) for line in overview.read_text(encoding='utf-8').splitlines()):
        return []
    patterns = [pattern(item) for item in shared(root)]
    return [item for item in changed(root, overview) if any(found.match(item) for found in patterns)]


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--change', required=True, help='carpeta del change en docs/changes/')
    args = parser.parse_args()
    try:
        found = check(args.root, args.change)
    except (SharedError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    if found:
        names = ', '.join(f'`{item}`' for item in found)
        print(f'Modificaste {names}, que usan otros proyectos. Continúa desde el workspace', file=sys.stderr)
        return 1
    print('Sin archivos compartidos.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
