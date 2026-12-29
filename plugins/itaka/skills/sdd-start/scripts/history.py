"""Historial de changes en docs/changes/overview.md.

Uso: python3 history.py --root <proyecto> close <change>
Es el único código que escribe docs/changes/overview.md. Una fila por change, de la más reciente
a la más antigua: título (enlazado mientras está abierto), quién lo creó, cuándo y cuándo se cerró.
Al cerrar un change, su fila pierde el enlace, recibe la fecha del día y su línea sale del índice.
Si el overview no existe, se crea con una fila por cada change del índice, tomada de Git.
"""
import argparse
from datetime import date
from pathlib import Path
import re
import subprocess
import sys

HEADER = ('# Overview\n\n'
          '| Change | Creado por | Creado el | Cerrado el |\n'
          '| --- | --- | --- | --- |\n')
OVERVIEW_LINK = '- [Overview](overview.md) — historial de changes, con su autor y sus fechas.'
OPEN = '—'
LINK = re.compile(r'^\[(.+)\]\(([a-z0-9]+(?:-[a-z0-9]+)*)/index\.md\)$')
ENTRY = re.compile(r'^- \[(.+?)\]\(([a-z0-9]+(?:-[a-z0-9]+)*)/index\.md\)')


class HistoryError(Exception):
    pass


def git(root, *args):
    try:
        result = subprocess.run(['git', '-C', str(root), *args], capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return ''
    return result.stdout.strip() if result.returncode == 0 else ''


def user_name(root):
    """Nombre de quien crea el change; falla si git config user.name está vacío."""
    name = git(root, 'config', 'user.name')
    if not name:
        raise HistoryError('git config user.name está vacío: configúralo para registrar quién crea '
                           'el change, por ejemplo: git config user.name "Ana Pérez"')
    return name


def parse(text):
    """Filas de la tabla como listas [change, creado por, creado el, cerrado el]."""
    if not text.startswith(HEADER):
        raise HistoryError('docs/changes/overview.md no tiene el encabezado del historial')
    rows = []
    for line in text[len(HEADER):].splitlines():
        if not line.strip():
            continue
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if len(cells) != 4:
            raise HistoryError(f'fila no válida en docs/changes/overview.md: {line}')
        rows.append(cells)
    return rows


def render(rows):
    return HEADER + ''.join(f'| {" | ".join(row)} |\n' for row in rows)


def slug_of(row):
    found = LINK.match(row[0])
    return found.group(2) if found else None


def adopted(root, changes):
    """Filas de los changes del índice, con el autor y la fecha del commit que agregó su overview."""
    rows = []
    for title, slug in changes:
        found = git(root, 'log', '--diff-filter=A', '--format=%an|%as', '--',
                    f'docs/changes/{slug}/overview.md').splitlines()
        name, day = found[-1].split('|', 1) if found else (OPEN, OPEN)
        rows.append([f'[{title}]({slug}/index.md)', name, day, OPEN])
    dated = sorted((row for row in rows if row[2] != OPEN), key=lambda row: row[2], reverse=True)
    return dated + [row for row in rows if row[2] == OPEN]


def entries(text):
    return [(found.group(1), found.group(2)) for found in map(ENTRY.match, text.splitlines()) if found]


def current(root):
    """Filas del historial; si no existe, las de los changes del índice."""
    overview = root/'docs/changes/overview.md'
    if overview.is_file():
        return parse(overview.read_text(encoding='utf-8'))
    index = root/'docs/changes/index.md'
    return adopted(root, entries(index.read_text(encoding='utf-8')) if index.is_file() else [])


def with_link(text):
    """Índice con el enlace al overview como primera línea de la lista."""
    if '](overview.md)' in text:
        return text
    lines = text.rstrip('\n').split('\n')
    at = next((i for i, line in enumerate(lines) if line.startswith('- ')), None)
    if at is None:
        return '\n'.join(lines) + '\n\n' + OVERVIEW_LINK + '\n'
    return '\n'.join(lines[:at] + [OVERVIEW_LINK] + lines[at:]) + '\n'


def added(root, slug, title, name, today=None):
    """Contenido del overview con la fila del change nuevo arriba."""
    rows = current(root)
    if not any(slug_of(row) == slug for row in rows):
        rows.insert(0, [f'[{title}]({slug}/index.md)', name, (today or date.today()).isoformat(), OPEN])
    return render(rows)


def close(root, slug, today=None):
    """Cierra la fila del change y lo quita del índice. Devuelve las acciones."""
    root = Path(root).resolve()
    rows = current(root)
    row = next((row for row in rows if slug_of(row) == slug), None)
    if row is None:
        raise HistoryError(f'{slug} no está abierto en docs/changes/overview.md')
    row[0] = LINK.match(row[0]).group(1)
    row[3] = (today or date.today()).isoformat()
    overview = root/'docs/changes/overview.md'
    overview.write_text(render(rows), encoding='utf-8', newline='\n')
    actions = [f'cerrar {slug} en docs/changes/overview.md']
    index = root/'docs/changes/index.md'
    if index.is_file():
        lines = index.read_text(encoding='utf-8').splitlines()
        kept = [line for line in lines if f']({slug}/index.md)' not in line]
        text = with_link('\n'.join(kept).rstrip('\n') + '\n')
        if text != index.read_text(encoding='utf-8'):
            index.write_text(text, encoding='utf-8', newline='\n')
            if kept != lines:
                actions.append(f'quitar {slug} de docs/changes/index.md')
    return actions


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('command', choices=['close'])
    parser.add_argument('change', help='nombre de la carpeta del change')
    args = parser.parse_args()
    try:
        for line in close(args.root, args.change):
            print(line)
    except (HistoryError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
