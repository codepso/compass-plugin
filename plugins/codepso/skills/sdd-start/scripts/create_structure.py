"""Crea la estructura base de un change en docs/changes/.

Uso: python3 create_structure.py --root <proyecto> --change <carpeta> --objective <texto>
                    [--title <título>] [--summary <texto>] [--quick] [--only-this-project] [--check]
Nunca sobrescribe archivos: en un change existente solo crea lo que falta.
Con --quick, o si el overview.md ya tiene la línea **Type:** quick-change, crea solo index.md,
overview.md y plan.md.
En un proyecto migrado a un workspace (workspace.migrated: true), solo crea el change con
--only-this-project, y entonces escribe en su overview.md la línea **Workspace:** con quién lo
autorizó (git config user.name) y la fecha.
Agrega la fila del change en docs/changes/overview.md con history.py. Falla sin crear nada si
git config user.name está vacío.
"""
import argparse
from datetime import date
import importlib.util
import subprocess
from pathlib import Path
import re
import sys

SKILLS = Path(__file__).resolve().parents[2]
NAME = re.compile(r'[a-z0-9]+(-[a-z0-9]+)*')
# Enlaces del index.md del change, en orden. Discover lo añade el stage Discover.
LINKS = [('Overview', 'overview.md'), ('Debt', 'debt.md'),
         ('Specification', 'specification.md'), ('Design', 'design.md'),
         ('Changelog', 'changelog.md'), ('Releases', 'releases/index.md'),
         ('Research', 'research/index.md'), ('Resources', 'resources/index.md')]
QUICK_LINKS = [('Overview', 'overview.md'), ('Plan', 'plan.md')]
QUICK = '**Type:** quick-change'


class NewError(Exception):
    pass


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


history = load('sdd_history', SKILLS/'sdd-start/scripts/history.py')


def block(path):
    """Contenido del bloque ```markdown de una plantilla."""
    text = path.read_text(encoding='utf-8')
    return re.search(r'^```markdown\n(.*?)\n```$', text, re.S | re.M).group(1) + '\n'


def target(root, relative):
    """Ruta de destino, siempre dentro del proyecto."""
    path = root/relative
    if not path.resolve().is_relative_to(root):
        raise NewError(f'{relative} apunta fuera del proyecto')
    return path


def migrated(root):
    """Sección workspace del proyecto si está migrado; si no, None. Lee config.yaml con setup.py."""
    path = root/'.codepso/config.yaml'
    if not path.is_file():
        return None
    setup = load('codepso_setup', SKILLS/'setup/scripts/setup.py')
    try:
        section = setup.parse(path.read_text(encoding='utf-8')).get('workspace')
    except setup.SetupError as error:
        raise NewError(str(error)) from None
    return section if isinstance(section, dict) and section.get('migrated') == 'true' else None


def authorization(root, section, only_this_project):
    """Línea **Workspace:** del overview.md, o None si el change no es una excepción."""
    if section is None:
        if only_this_project:
            raise NewError('--only-this-project solo se usa en un proyecto migrado a un workspace')
        return None
    if not only_this_project:
        raise NewError(f'Crea el change desde el workspace `{section["id"]}`: {section["repository"]}')
    try:
        name = subprocess.run(['git', '-C', str(root), 'config', 'user.name'],
                              capture_output=True, text=True, encoding='utf-8').stdout.strip()
    except OSError:
        name = ''
    if not name:
        raise NewError('git config user.name está vacío: configúralo para registrar quién autoriza '
                       'el change, por ejemplo: git config user.name "Ana Pérez"')
    return f'**Workspace:** no requerido, autorizado por {name} el {date.today().isoformat()}'


def title_of(slug):
    return slug.replace('-', ' ').capitalize()


def full_files():
    """Archivos iniciales de un change completo, sin index.md ni overview.md: [(nombre, contenido)]."""
    return [('debt.md', block(SKILLS/'sdd-start/assets/debt-template.md')),
            *((f'{name}.md', f'# {title_of(name)}\n') for name in ('specification', 'design', 'changelog')),
            *((f'{name}/index.md', f'# {title_of(name)}\n') for name in ('releases', 'research', 'resources'))]


def link_lines(text, links):
    """Líneas de enlace que faltan en un índice."""
    return [f'- [{label}]({href})' for label, href in links if f']({href})' not in text]


def append(text, lines):
    return text.rstrip('\n') + '\n' + ('\n' if not re.search(r'\n- \[', text) else '') \
        + '\n'.join(lines) + '\n'


def plan(root, slug, objective, title, summary, workspace=None, author=None,
         quick=False):
    """Devuelve (cambios, avisos) sin escribir."""
    changes, notices = [], []
    base = f'docs/changes/{slug}'
    folder = target(root, base)
    if folder.exists() and not folder.is_dir():
        raise NewError(f'{base} no es una carpeta')

    def new(relative, content):
        path = target(root, relative)
        if path.is_symlink() or path.exists():
            if not path.is_file():
                notices.append(f'{relative}: ya existe y no es un archivo; no se toca')
        else:
            changes.append(('crear', path, content))

    overview = target(root, base + '/overview.md')
    if overview.is_file():
        existing = QUICK in overview.read_text(encoding='utf-8').splitlines()
        if quick and not existing:
            raise NewError(f'{base} ya existe y no es un quick-change')
        quick = existing
    links = QUICK_LINKS if quick else LINKS

    index = target(root, base + '/index.md')
    if index.is_file():
        missing = link_lines(index.read_text(encoding='utf-8'), links)
        if missing:
            changes.append(('agregar enlaces en', index,
                            append(index.read_text(encoding='utf-8'), missing)))
    else:
        new(base + '/index.md', f'# {title}\n\n' + '\n'.join(link_lines('', links)) + '\n')

    if overview.exists():
        notices.append(f'{base}/overview.md ya existe; no se toca')
    elif not objective:
        raise NewError('falta --objective para crear el overview.md')
    else:
        content = block(SKILLS/'sdd-start/assets'/('quick-overview-template.md' if quick else 'overview-template.md'))
        content = content.replace('<nombre-de-la-carpeta>', slug)
        content = content.replace('<Objetivo o requerimiento principal acordado>', objective.strip())
        if workspace:
            content = re.sub(r'^(\*\*Stage Status:\*\*.*)$', lambda found: found.group(1) + '\n\n' + workspace,
                             content, count=1, flags=re.M)
        new(base + '/overview.md', content)

    for name, content in (('plan.md', '# Plan\n'),) if quick else full_files():
        new(f'{base}/{name}', content)

    listing = target(root, 'docs/changes/index.md')
    entry = [f'- [{title}]({slug}/index.md)' + (f' — {summary.strip()}' if summary else '')]
    if listing.is_file():
        text = listing.read_text(encoding='utf-8')
        updated = history.with_link(text if f']({slug}/index.md)' in text else append(text, entry))
        if updated != text:
            changes.append(('agregar el change en', listing, updated))
    else:
        new('docs/changes/index.md', '# Changes\n\n' + history.OVERVIEW_LINK + '\n' + entry[0] + '\n')

    registry = target(root, 'docs/changes/overview.md')
    try:
        content = history.added(root, slug, title, author)
    except history.HistoryError as error:
        raise NewError(str(error)) from None
    if not registry.is_file():
        new('docs/changes/overview.md', content)
    elif content != registry.read_text(encoding='utf-8'):
        changes.append(('agregar el change en', registry, content))
    if not changes:
        notices.append('el change ya tiene su estructura base')
    return changes, notices


def create(root, slug, objective=None, title=None, summary=None, check=False,
           only_this_project=False, quick=False):
    """Devuelve (cambios, avisos). Con check no escribe nada."""
    root = Path(root).resolve()
    if not (root/'docs').is_dir():
        raise NewError(f'no existe {root/"docs"}')
    if not NAME.fullmatch(slug or ''):
        raise NewError(f'nombre de carpeta no válido: {slug!r}; usa minúsculas y guiones')
    workspace = authorization(root, migrated(root), only_this_project)
    try:
        author = history.user_name(root)
    except history.HistoryError as error:
        raise NewError(str(error)) from None
    changes, notices = plan(root, slug, objective, title or title_of(slug), summary, workspace, author,
                            quick)
    if not check:
        for _, path, content in changes:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8', newline='\n')
    return [f'{action} {path.relative_to(root).as_posix()}'
            for action, path, _ in changes], notices


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--change', required=True, help='nombre de la carpeta del change')
    parser.add_argument('--objective', help='objetivo acordado para el overview.md')
    parser.add_argument('--title', help='título del index.md; por defecto, el de la carpeta')
    parser.add_argument('--summary', help='descripción breve en docs/changes/index.md')
    parser.add_argument('--quick', action='store_true',
                        help='crea un quick-change: index.md, overview.md y plan.md')
    parser.add_argument('--only-this-project', action='store_true',
                        help='en un proyecto migrado, el usuario autorizó un change de solo este proyecto')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    args = parser.parse_args()
    try:
        changes, notices = create(args.root, args.change, args.objective,
                                  args.title, args.summary, args.check, args.only_this_project,
                                  args.quick)
    except (NewError, OSError, UnicodeDecodeError) as error:
        print(error, file=sys.stderr)
        return 1
    for line in changes:
        print(('pendiente: ' if args.check else '') + line)
    for line in notices:
        print('aviso: ' + line)
    if not changes:
        print('No hay nada que crear.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
