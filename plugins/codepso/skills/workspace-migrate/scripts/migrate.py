"""Migra al workspace el knowledge de un proyecto que usa Compass.

Uso: python3 migrate.py --root <workspace> status
     python3 migrate.py --root <workspace> check <clave>
     python3 migrate.py --root <workspace> finish <clave> [--shared <patrón> ...]

status muestra el estado de cada proyecto de .codepso/workspace.yml. check comprueba que un
proyecto se pueda migrar. finish es el último paso: si el workspace no tiene cambios sin commit
y sus features pasan check_knowledge.py, borra el docs/knowledge/ del proyecto salvo index.md,
escribe en index.md el enlace al workspace y la sección workspace de su .codepso/config.yaml con
migrated: true. Si algo falla, no escribe nada. Lee workspace.yml con catalog.py y config.yaml
con setup.py, para que cada formato tenga un solo lector.
"""
import argparse
import importlib.util
from pathlib import Path
import shutil
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]
TEMPLATE = SKILLS.parent/'knowledge/okf/templates/migrated-index-template.md'
CHECK = SKILLS/'sdd-close/scripts/check_knowledge.py'
NO_WORKSPACE = 'Esta skill solo funciona en un workspace, y aquí no existe `.codepso/workspace.yml`'
IN_PROJECT = ('Este proyecto pertenece al workspace `{}`. Ejecuta la skill desde la carpeta '
              'del workspace')
NOT_CLONED, NO_COMPASS, NOT_MIGRATED, MIGRATED = 'No clonado', 'Sin Compass', 'Sin migrar', 'Migrado'


class MigrateError(Exception):
    pass


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


catalog = load('codepso_catalog', SKILLS/'okf-create/scripts/catalog.py')
setup = load('codepso_setup', SKILLS/'setup/scripts/setup.py')


def config(folder):
    """Datos del .codepso/config.yaml de una carpeta, o None si no existe."""
    path = folder/'.codepso/config.yaml'
    if not path.is_file():
        return None
    try:
        data = setup.parse(path.read_text(encoding='utf-8'))
        setup.validate(data)
    except setup.SetupError as error:
        raise MigrateError(f'{folder.name}: {error}') from None
    return data


def workspace(root):
    """Datos del workspace y sus proyectos: (workspace, [(clave, path)])."""
    if not (root/catalog.WORKSPACE).is_file():
        section = (config(root) or {}).get('workspace')
        if isinstance(section, dict) and section.get('id'):
            raise MigrateError(IN_PROJECT.format(section['id']))
        raise MigrateError(NO_WORKSPACE)
    try:
        projects = catalog.read_workspace(root)
        data = catalog.parse((root/catalog.WORKSPACE).read_text(encoding='utf-8'))
    except catalog.CatalogError as error:
        raise MigrateError(str(error)) from None
    return data['workspace'], [(key, path) for key, _, path in projects]


def state(root, path):
    folder = root/'projects'/path
    if not folder.is_dir():
        return NOT_CLONED
    data = config(folder)
    if data is None:
        return NO_COMPASS
    section = data.get('workspace') or {}
    return MIGRATED if section.get('migrated') == 'true' else NOT_MIGRATED


def status(root):
    """[(clave, estado)] en el orden de workspace.yml."""
    root = Path(root).resolve()
    _, projects = workspace(root)
    return [(key, state(root, path)) for key, path in projects]


def check(root, key):
    """Comprueba que el proyecto se pueda migrar. Devuelve su carpeta."""
    root = Path(root).resolve()
    _, projects = workspace(root)
    paths = dict(projects)
    if key not in paths:
        raise MigrateError(f'el proyecto «{key}» no está en {catalog.WORKSPACE}')
    path = paths[key]
    found = state(root, path)
    if found == NOT_CLONED:
        raise MigrateError(f'`{key}` no está en `projects/{path}`. Clónalo antes de migrar')
    if found == NO_COMPASS:
        raise MigrateError(f'`{key}` no usa Compass. Configúralo con setup antes de migrar')
    if found == MIGRATED:
        raise MigrateError(f'`{key}` ya está migrado')
    folder = root/'projects'/path
    changes = folder/'docs/changes'
    open_changes = sorted(item.name for item in changes.iterdir()
                          if item.is_dir() and not item.name.startswith('.')) if changes.is_dir() else []
    if open_changes:
        names = ', '.join(f'`{name}`' for name in open_changes)
        raise MigrateError(f'`{key}` tiene changes abiertos: {names}. Ciérralos antes de migrar')
    return folder


def index(section):
    """Texto del docs/knowledge/index.md de un proyecto migrado, desde su plantilla."""
    text = TEMPLATE.read_text(encoding='utf-8')
    text = text.split('```markdown\n', 1)[1].split('\n```', 1)[0] + '\n'
    return text.replace('<id>', section['id']).replace('<repository>', section['repository'])


def with_workspace(text, section):
    """config.yaml con la sección workspace reemplazada."""
    lines, kept, inside = text.splitlines(), [], False
    for line in lines:
        if not line.startswith((' ', '\t')) and line.strip():
            inside = line.split(':', 1)[0].strip() == 'workspace'
        if not inside:
            kept.append(line)
    base = '\n'.join(kept).rstrip('\n') + '\n'
    return base + setup.render_workspace(section)


def clean(root):
    """El workspace no tiene cambios sin commit, fuera de projects/."""
    try:
        result = subprocess.run(['git', '-C', str(root), 'status', '--porcelain', '--untracked-files=all'],
                                capture_output=True, text=True, encoding='utf-8')
    except OSError:
        raise MigrateError('no se encontró git') from None
    if result.returncode != 0:
        raise MigrateError('el workspace debe ser un repositorio de git')
    pending = [line[3:] for line in result.stdout.splitlines() if not line[3:].startswith('projects/')]
    if pending:
        raise MigrateError('el workspace tiene cambios sin commit: ' + ', '.join(pending) +
                           '. Haz primero el commit del workspace')


def finish(root, key, shared=()):
    """Último paso de la migración. Devuelve las acciones realizadas."""
    root = Path(root).resolve()
    folder = check(root, key)
    clean(root)
    result = subprocess.run([sys.executable, str(CHECK), '--root', str(root)],
                            capture_output=True, text=True, encoding='utf-8')
    if result.returncode != 0:
        raise MigrateError('las features del workspace no pasan check_knowledge.py:\n' +
                           (result.stderr or result.stdout).strip())
    knowledge = folder/'docs/knowledge'
    info, _ = workspace(root)
    section = {'id': info['id'], 'repository': info['repository'], 'migrated': 'true',
               'shared': [item for item in shared if item]}
    path = folder/'.codepso/config.yaml'
    text = with_workspace(path.read_text(encoding='utf-8'), section)
    try:
        setup.validate(setup.parse(text))
    except setup.SetupError as error:
        raise MigrateError(f'{key}: {error}') from None
    removed = sorted(item for item in knowledge.iterdir() if item.name != 'index.md') \
        if knowledge.is_dir() else []
    for item in removed:
        shutil.rmtree(item) if item.is_dir() and not item.is_symlink() else item.unlink()
    setup.write(knowledge/'index.md', index(section))
    setup.write(path, text)
    relative = f'projects/{folder.relative_to(root/"projects").as_posix()}'
    return ([f'borrar {relative}/docs/knowledge/{item.name}' for item in removed] +
            [f'escribir {relative}/docs/knowledge/index.md',
             f'escribir {relative}/.codepso/config.yaml'])


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del workspace')
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('status', help='estado de cada proyecto')
    command = commands.add_parser('check', help='comprueba que un proyecto se pueda migrar')
    command.add_argument('key', help='clave del proyecto en workspace.yml')
    command = commands.add_parser('finish', help='último paso de la migración')
    command.add_argument('key', help='clave del proyecto en workspace.yml')
    command.add_argument('--shared', nargs='*', default=[], help='patrones de archivos compartidos')
    args = parser.parse_args()
    try:
        if args.command == 'status':
            found = status(args.root)
            width = max(len(key) for key, _ in found)
            for key, value in found:
                print(f'{key.ljust(width)}  {value}')
            ready = [key for key, value in found if value == NOT_MIGRATED]
            print('Se puede migrar: ' + ', '.join(ready) if ready else 'No hay proyectos para migrar.')
        elif args.command == 'check':
            check(args.root, args.key)
            print(f'`{args.key}` se puede migrar.')
        else:
            for line in finish(args.root, args.key, args.shared):
                print(line)
            print(f'`{args.key}` migrado.')
    except (MigrateError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
