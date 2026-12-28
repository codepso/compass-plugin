"""Indica en qué sección del CHANGELOG.md de la raíz se escribe lo que entregó un change.

Uso: python3 changelog.py --root <proyecto o workspace>

Solo lee. Un proyecto usa versiones si su CHANGELOG.md tiene una sección de versión o de lo no
publicado, o si el repositorio tiene etiquetas como v1.2.0. Con versiones, la sección es la de
lo no publicado, con el nombre que ya tenga. Sin versiones, la de la fecha del día. Las líneas
las redacta el agente.
"""
import argparse
from datetime import date
from pathlib import Path
import re
import subprocess
import sys

NAME = 'CHANGELOG.md'
HEADING = re.compile(r'^(#{1,3})\s+(.+?)\s*$')
UNRELEASED = re.compile(r'^\[?(unreleased|sin publicar|no publicado|por publicar)\b', re.I)
VERSION = re.compile(r'^\[?v?\d+\.\d+(\.\d+)?\b', re.I)
TAG = re.compile(r'(^|[@/-])v?\d+\.\d+\.\d+')


def changelog(root):
    """El changelog de la raíz, aunque su nombre use otras mayúsculas; None si no existe."""
    return next((path for path in sorted(root.iterdir())
                 if path.is_file() and path.name.lower() == NAME.lower()), None)


def headings(text):
    """Títulos del documento, fuera de los bloques de código: [(línea, texto)]."""
    found, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
        match = None if fenced else HEADING.match(line)
        if match:
            found.append((line.rstrip(), match.group(2)))
    return found


def tagged(root):
    """Si el repositorio tiene etiquetas de versión."""
    try:
        result = subprocess.run(['git', '-C', str(root), 'tag', '--list'], capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return False
    return result.returncode == 0 and any(TAG.search(line) for line in result.stdout.splitlines())


def section(root, today=None):
    """(archivo, si existe, sección, si existe, título que queda debajo si hay que crearla)."""
    root = Path(root).resolve()
    path = changelog(root)
    titles = headings(path.read_text(encoding='utf-8')) if path else []
    name = path.name if path else NAME
    unreleased = next((line for line, text in titles if UNRELEASED.match(text)), None)
    if unreleased:
        return name, True, unreleased, True, None
    version = next((line for line, text in titles if VERSION.match(text)), None)
    if version or tagged(root):
        wanted = '## [Unreleased]' if version and '[' in version else '## Unreleased'
    else:
        wanted = f'## {(today or date.today()).isoformat()}'
        if any(line == wanted for line, _ in titles):
            return name, True, wanted, True, None
    below = next((line for line, _ in titles if not line.startswith('# ') or line == version), None)
    return name, path is not None, wanted, False, below


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='raíz del proyecto o del workspace')
    args = parser.parse_args()
    try:
        name, exists, wanted, present, below = section(args.root)
    except (OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    print(f'Archivo: {name} ({"ya existe" if exists else "créalo con el título # Changelog"})')
    if present:
        print(f'Sección: {wanted} (ya existe: agrega ahí las líneas)')
    else:
        print(f'Sección: {wanted} (créala ' + (f'encima de «{below}»)' if below else 'al final del archivo)'))
    return 0


if __name__ == '__main__':
    sys.exit(main())
