"""Responde a la skill compass: estado de los changes, siguiente paso, inicio y ayuda.

Uso: python3 compass.py [--root <carpeta>] [status | next [<change>] | new | help]

Sin opción muestra el estado y las opciones; con otra palabra, las opciones y el catálogo de
skills. Sin configurar Compass solo funcionan la ayuda y el uso sin opción. Encuentra el
proyecto con repository.py, que también comprueba git y GitHub CLI; la ayuda no lo exige.
Solo lee. Los changes abiertos y su autor salen del historial, y el tipo y el stage, del
overview.md de cada change. En un workspace agrega los changes pendientes de sus proyectos
migrados. Reutiliza los lectores de sync.py, para que cada formato tenga uno solo.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
SKILLS = Path(__file__).resolve().parents[2]
CONFIG = '.codepso/config.yaml'
GUIDES = 'https://github.com/codepso/compass-plugin/blob/v{}/docs/resources/guides/index.md'
OPTIONS = '''Opciones de `compass`:

- `status`: muestra los changes abiertos, en qué phase y stage están y qué sigue.
- `next`: propone el siguiente paso y lo empieza cuando lo confirmas.
- `new`: empieza algo nuevo. Puedes agregar tu idea.
- `help`: muestra esta ayuda.

En Claude se usa `/codepso:compass <opción>` y en Codex, `$codepso:compass <opción>`.'''
SETUP = ('Codepso Compass no está configurado en este proyecto. Para configurarlo, ejecuta '
         '`/codepso:setup` en Claude o `$codepso:setup` en Codex.')
# Valores del overview.md de un change, en español y en inglés.
STATUS = {'En progreso': False, 'In progress': False, 'Terminado': True, 'Done': True}
# Stages de cada phase. El overview.md guarda el stage, y la phase se deduce de él.
PHASES = {'Start': ('Create', 'Discover', 'Releases'),
          'Propose': ('Specify', 'Design', 'Tasks', 'Plan'),
          'Apply': ('Implement', 'Verify'),
          'Close': ('Close release', 'Close change')}
PHASE = {stage: phase for phase, stages in PHASES.items() for stage in stages}
# Recorrido de un quick-change, de un change antes de sus releases y de cada release.
QUICK = ('Plan', 'Implement', 'Verify', 'Close change')
CHANGE = ('Discover', 'Releases')
RELEASE = ('Releases', 'Specify', 'Design', 'Tasks', 'Implement', 'Verify', 'Close release')
SKILL_LINE = re.compile(r'^- \[.+?\]\(([a-z0-9-]+)/SKILL\.md\) — (.+)$')
TITLE = re.compile(r'^\[(.+)\]\([^)]*\)$')
NONE = '—'
NO_CHANGES = 'No hay changes abiertos. Para empezar algo nuevo, usa `compass new`.'


class CompassError(Exception):
    pass


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sync = load('codepso_sync', SKILLS/'workspace-sync/scripts/sync.py')
repository = load('codepso_repository', SKILLS/'setup/scripts/repository.py')
migrate, history = sync.migrate, sync.history


def title(cell):
    found = TITLE.match(cell)
    return found.group(1) if found else cell


def releases(lines):
    """Filas de la tabla de releases: [(número, título, cerrada, stage, estado)]."""
    rows, inside = [], False
    for line in lines:
        if not line.startswith('|'):
            inside = False
            continue
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if cells[0] == 'No.':
            inside = True
        elif inside and len(cells) == 5 and cells[0].isdigit():
            rows.append((cells[0], title(cells[1]), STATUS.get(cells[2], False), cells[3], cells[4]))
    return sorted(rows, key=lambda row: int(row[0]))


def label(stage):
    """Phase y stage, como `Propose · Design`."""
    return f'{PHASE[stage]} · {stage}'


def skill(stage):
    return f'sdd-{PHASE[stage].lower()}'


def step(stages, stage, state):
    """(stage, qué sigue, skill) según el stage guardado."""
    if stage not in stages or state not in STATUS:
        return 'No se reconoce el stage', 'Revisar su `overview.md`', None
    done = STATUS[state]
    if done and stage != stages[-1]:
        target = stages[stages.index(stage) + 1]
        return f'{label(stage)} terminado', label(target), skill(target)
    return f'{label(stage)} {"terminado" if done else "en progreso"}', f'Continuar {label(stage)}', skill(stage)


def read_change(root, slug):
    """Tipo, release, stage y qué sigue de un change, de su overview.md."""
    found = {'type': NONE, 'release': NONE, 'stage': 'No se puede leer su `overview.md`',
             'next': 'Revisar su `overview.md`', 'skill': None}
    try:
        lines = (root/'docs/changes'/slug/'overview.md').read_text(encoding='utf-8').splitlines()
    except (OSError, UnicodeDecodeError):
        return found
    stage, state = sync.field(lines, '**Stage:**'), sync.field(lines, sync.STATUS)
    quick = sync.field(lines, '**Type:**') == 'quick-change'
    found['type'] = 'Quick-change' if quick else 'Completo'
    rows = [] if quick else releases(lines)
    if state == sync.PENDING:
        values = f'{label("Close change")} terminado', 'Pasarlo al workspace', 'workspace-sync'
    elif quick:
        values = step(QUICK, stage, state)
    elif rows and STATUS.get(state, True):
        current = next((row for row in rows if not row[2]), None)
        if current:
            found['release'] = f'{current[0]} {current[1]}'
            values = step(RELEASE, current[3], current[4])
        else:
            values = 'Releases cerradas', label('Close change'), skill('Close change')
    else:
        values = step(CHANGE, stage, state)
    found['stage'], found['next'], found['skill'] = values
    return found


def changes(root):
    """Changes abiertos del historial, en su orden."""
    try:
        rows = history.current(root)
    except (history.HistoryError, UnicodeDecodeError) as error:
        raise CompassError(str(error)) from None
    return [{'id': history.slug_of(row), 'title': title(row[0]), 'author': row[1],
             **read_change(root, history.slug_of(row))}
            for row in rows if row[3] == history.OPEN and history.slug_of(row)]


def workspace(root):
    """Pendientes de los proyectos migrados y avisos de un workspace."""
    if not (root/migrate.catalog.WORKSPACE).is_file():
        return [], []
    pending, missing, notes = [], [], []
    try:
        _, projects = migrate.workspace(root)
    except migrate.MigrateError as error:
        return [], [f'No se pudieron revisar los proyectos: {error}']
    for key, path in projects:
        try:
            state = migrate.state(root, path)
            if state == migrate.NOT_CLONED:
                missing.append(f'`{key}`')
            elif state == migrate.MIGRATED:
                pending += [{'id': f'{key}/{change}', 'project': key, 'change': change, 'day': day,
                             'release': NONE, 'next': 'Pasarlo al workspace', 'skill': 'workspace-sync'}
                            for change, day in sync.pending(root/'projects'/path)]
        except (migrate.MigrateError, OSError, UnicodeDecodeError) as error:
            notes.append(f'No se pudo revisar `{key}`: {error}')
    if missing:
        notes.insert(0, f'Proyectos sin clonar, que no se pudieron revisar: {", ".join(missing)}.')
    return pending, notes


def table(header, rows):
    lines = [header, ['---'] * len(header), *rows]
    return '\n'.join(f'| {" | ".join(line)} |' for line in lines)


def status(root):
    opened = changes(root)
    pending, notes = workspace(root)
    parts = [table(['Change', 'Tipo', 'Creado por', 'Release', 'Stage', 'Qué sigue'],
                   [[item['title'], item['type'], item['author'], item['release'], item['stage'],
                     item['next']] for item in opened]) if opened else NO_CHANGES]
    if pending:
        parts += ['Pendientes de pasar al workspace:',
                  table(['Proyecto', 'Change', 'Autorizado el', 'Qué sigue'],
                        [[item['project'], item['change'], item['day'], item['next']] for item in pending])]
    return '\n\n'.join(parts + notes)


def described(item):
    """Qué sigue, con su release."""
    return item['next'] + (f' en la release {item["release"]}' if item['release'] != NONE else '')


def proposal(root, item):
    text = f'Siguiente paso de `{item["id"]}`: {described(item)}.'
    if item['skill'] is None:
        return text
    if item['skill'] == 'workspace-sync' and 'project' not in item:
        section = (migrate.config(root) or {}).get('workspace') or {}
        return text + f'\n\nHazlo desde la carpeta del workspace `{section.get("id", NONE)}`, con `workspace-sync`.'
    return text + f'\n\nSkill: `{item["skill"]}`'


def following(root, name=None):
    """Propuesta del siguiente paso, o la lista de changes si hay varios."""
    pending, notes = workspace(root)
    items = changes(root) + pending
    if not items:
        return '\n\n'.join([NO_CHANGES] + notes)
    if name:
        item = next((item for item in items if item['id'] == name), None)
        if item is None:
            raise CompassError(f'`{name}` no es un change abierto. Abiertos: '
                               + ', '.join(f'`{item["id"]}`' for item in items))
        return proposal(root, item)
    if len(items) == 1:
        return '\n\n'.join([proposal(root, items[0])] + notes)
    lines = [f'{number}. `{item["id"]}`' + (f' ({item["author"]})' if 'author' in item else '')
             + f': {described(item)}' for number, item in enumerate(items, 1)]
    return '\n\n'.join(['¿Con cuál seguimos?', '\n'.join(lines)] + notes)


def guide():
    """Versión del plugin, opciones y guías de esa versión."""
    version = json.loads((SKILLS.parent/'plugin.json').read_text(encoding='utf-8'))['version']
    return f'Codepso Compass {version}\n\n{OPTIONS}\n\nGuías: {GUIDES.format(version)}'


def catalog():
    """Skills del plugin, de skills/index.md."""
    lines = (SKILLS/'index.md').read_text(encoding='utf-8').splitlines()
    found = [SKILL_LINE.match(line) for line in lines]
    return 'Skills de Compass:\n\n' + '\n'.join(f'- `{item.group(1)}`: {item.group(2)}'
                                               for item in found if item)


def answer(start, option=None, name=None):
    if option == 'help':
        # La ayuda no exige nada: si falta un requisito, lo dice al final.
        try:
            root, problem = repository.check(start)[0], None
        except repository.RepositoryError as error:
            root, problem = None, str(error)
        return guide() + (f'\n\n{problem}' if problem else '' if root else f'\n\n{SETUP}')
    root = repository.check(start)[0]
    if option is None and root is None:
        return guide() + f'\n\n{SETUP}'
    if root is None:
        return SETUP
    if option not in (None, 'status', 'next', 'new'):
        return f'{OPTIONS}\n\n{catalog()}'
    migrate.config(root)
    if option == 'new':
        return 'Skill: `sdd-start`'
    if option == 'next':
        return following(root, name)
    return status(root) + ('' if option else f'\n\n{OPTIONS}')


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta actual')
    parser.add_argument('option', nargs='?', help='status, next, new o help')
    parser.add_argument('change', nargs='*', help='change elegido, con next')
    args = parser.parse_args()
    try:
        print(answer(args.root, args.option, ' '.join(args.change)))
    except (CompassError, migrate.MigrateError, repository.RepositoryError, OSError,
            UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
