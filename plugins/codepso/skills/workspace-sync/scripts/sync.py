"""Pone al día un workspace con los changes autorizados en sus proyectos migrados.

Uso: python3 sync.py --root <workspace> status
     python3 sync.py --root <workspace> defer <clave> <change> --reason <motivo>
     python3 sync.py --root <workspace> remove <clave> <change>

status lista, por proyecto migrado, sus changes con Stage Status: Pendiente de workspace, y
siempre regenera docs/catalog.md. defer anota en el change por qué sigue pendiente. remove,
después del commit del workspace, borra el change del proyecto y cierra su fila del historial
con history.py de sdd-start. Reutiliza migrate.py para leer el workspace y el estado de cada proyecto.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import shutil
import sys

SKILLS = Path(__file__).resolve().parents[2]
PENDING = 'Pendiente de workspace'
STATUS = '**Stage Status:**'
WORKSPACE = '**Workspace:**'
REASON = '**Motivo:**'
DATE = re.compile(r'\bel (\d{4}-\d{2}-\d{2})\s*$')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


migrate = load('codepso_migrate', SKILLS/'workspace-migrate/scripts/migrate.py')
history = load('sdd_history', SKILLS/'sdd-start/scripts/history.py')
SyncError = migrate.MigrateError


def field(lines, name):
    for line in lines:
        if line.startswith(name):
            return line[len(name):].strip()
    return None


def pending(folder):
    """Changes pendientes de un proyecto: [(change, fecha)]."""
    found = []
    changes = folder/'docs/changes'
    for overview in sorted(changes.glob('*/overview.md')) if changes.is_dir() else []:
        lines = overview.read_text(encoding='utf-8').splitlines()
        if field(lines, STATUS) == PENDING:
            authorized = DATE.search(field(lines, WORKSPACE) or '')
            found.append((overview.parent.name, authorized.group(1) if authorized else '—'))
    return found


def status(root):
    """[(clave, change, estado, fecha)] y regenera el catálogo."""
    root = Path(root).resolve()
    _, projects = migrate.workspace(root)
    rows = []
    for key, path in projects:
        state = migrate.state(root, path)
        if state == migrate.NOT_CLONED:
            rows.append((key, '—', state, ''))
        elif state == migrate.MIGRATED:
            found = pending(root/'projects'/path)
            rows += [(key, change, PENDING, day) for change, day in found] or [(key, '—', 'sin pendientes', '')]
    try:
        migrate.catalog.catalog(root)
    except migrate.catalog.CatalogError as error:
        raise SyncError(str(error)) from None
    return rows


def change_folder(root, key, change):
    """Carpeta de un change pendiente de un proyecto migrado."""
    root = Path(root).resolve()
    _, projects = migrate.workspace(root)
    paths = dict(projects)
    if key not in paths:
        raise SyncError(f'el proyecto «{key}» no está en {migrate.catalog.WORKSPACE}')
    if migrate.state(root, paths[key]) != migrate.MIGRATED:
        raise SyncError(f'`{key}` no está migrado')
    folder = root/'projects'/paths[key]/'docs/changes'/change
    if change not in dict(pending(root/'projects'/paths[key])):
        raise SyncError(f'`{change}` no es un change {PENDING} de `{key}`')
    return folder


def defer(root, key, change, reason):
    """Anota el motivo debajo de la línea Workspace."""
    reason = ' '.join(reason.split())
    if not reason:
        raise SyncError('falta el motivo')
    overview = change_folder(root, key, change)/'overview.md'
    lines = [line for line in overview.read_text(encoding='utf-8').splitlines() if not line.startswith(REASON)]
    while len(lines) > 1 and not lines[-1].strip() and not lines[-2].strip():
        lines.pop()
    index = next(number for number, line in enumerate(lines) if line.startswith(WORKSPACE))
    lines[index + 1:index + 1] = ['', f'{REASON} {reason}']
    text = re.sub(r'\n{3,}', '\n\n', '\n'.join(lines).rstrip('\n') + '\n')
    migrate.setup.write(overview, text)
    return [f'anotar el motivo en {overview.relative_to(Path(root).resolve()).as_posix()}']


def remove(root, key, change):
    """Borra el change del proyecto, después del commit del workspace."""
    root = Path(root).resolve()
    folder = change_folder(root, key, change)
    migrate.clean(root)
    project = folder.parents[2]
    prefix = project.relative_to(root).as_posix() + '/'
    try:
        closed = history.close(project, change)
    except history.HistoryError as error:
        raise SyncError(str(error)) from None
    shutil.rmtree(folder)
    return [f'borrar {folder.relative_to(root).as_posix()}'] + [
        action.replace('docs/changes/', prefix + 'docs/changes/') for action in closed]


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del workspace')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('status', help='changes pendientes y catálogo al día')
    for name, text in (('defer', 'anota por qué un change sigue pendiente'),
                       ('remove', 'borra del proyecto un change ya pasado al workspace')):
        command = commands.add_parser(name, help=text)
        command.add_argument('key', help='clave del proyecto en workspace.yml')
        command.add_argument('change', help='carpeta del change en docs/changes/ del proyecto')
        if name == 'defer':
            command.add_argument('--reason', required=True, help='motivo')
    args = parser.parse_args()
    try:
        if args.command == 'status':
            rows = status(args.root)
            if not rows:
                print('No hay proyectos migrados ni sin clonar.')
            widths = [max((len(row[column]) for row in rows), default=0) for column in range(3)]
            for row in rows:
                print('   '.join(value.ljust(width) for value, width in zip(row, widths + [0])).rstrip())
            print('Catálogo actualizado.')
        elif args.command == 'defer':
            print('\n'.join(defer(args.root, args.key, args.change, args.reason)))
        else:
            print('\n'.join(remove(args.root, args.key, args.change)))
    except (SyncError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
