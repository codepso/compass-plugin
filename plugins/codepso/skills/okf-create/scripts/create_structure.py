"""Crea la documentación y las carpetas de agentes de un proyecto de software.

Uso: python3 create_structure.py --root <proyecto> [--name <nombre>] [--check] [--update-sync]
Nunca sobrescribe archivos; solo --update-sync reemplaza .agents/scripts/sync_agents.py.
Con knowledge.layout: own en .codepso/config.yaml no crea docs/knowledge/overview.md ni features/.
Solo en un workspace, con .codepso/workspace.yml, crea docs/catalog.md con catalog.py.
En un proyecto migrado a un workspace (workspace.migrated: true), docs/knowledge/ solo tiene
index.md, con el enlace al workspace de su plantilla.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

ASSETS = Path(__file__).resolve().parents[1]/'assets'
SKILLS = Path(__file__).resolve().parents[2]
MIGRATED_INDEX = SKILLS.parent/'knowledge/okf/templates/migrated-index-template.md'
IGNORED = {'rules.md', 'triage', '.DS_Store', '.gitkeep'}
KEPT = ('.agents/agents', '.agents/skills', '.claude/agents', '.claude/skills', '.codex/agents')
SYNC = '.agents/scripts/sync_agents.py'
# Archivos que no se crean cuando docs/knowledge/ tiene organización propia.
OWN_SKIPS = ('knowledge/overview.md', 'knowledge/features/')
OWN = re.compile(r'^knowledge:[ \t]*\n[ \t]+layout:[ \t]*[\'"]?own[\'"]?[ \t]*$', re.M)
# Un archivo de ejemplo por carpeta para saber si git la ignora.
TRACKED = {'docs/': 'docs/index.md', '.agents/': SYNC,
           '.claude/': '.claude/agents/rol.md', '.codex/': '.codex/agents/rol.toml'}


class CreateError(Exception):
    pass


def catalog_module():
    """catalog.py, en la misma carpeta que este script."""
    path = Path(__file__).resolve().with_name('catalog.py')
    spec = importlib.util.spec_from_file_location('codepso_catalog', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def workspace(root):
    """La carpeta es un workspace: tiene .codepso/workspace.yml."""
    return (root/'.codepso/workspace.yml').is_file()


def target(root, relative):
    """Ruta de destino, siempre dentro del proyecto."""
    path = root/relative
    if not path.resolve().is_relative_to(root):
        raise CreateError(f'{relative} apunta fuera del proyecto')
    return path


def blocked(root, path):
    """Primer elemento de la ruta que impide crearla."""
    for item in [*reversed(path.relative_to(root).parents), path.relative_to(root)]:
        current = root/item
        if current != path and (current.is_symlink() or current.exists()) and not current.is_dir():
            return item.as_posix()
    return None


def own(root):
    """docs/knowledge/ conserva la organización propia del proyecto."""
    config = root/'.codepso/config.yaml'
    return config.is_file() and bool(OWN.search(config.read_text(encoding='utf-8')))


def migrated(root):
    """Sección workspace del proyecto si ya está migrado; si no, None."""
    path = root/'.codepso/config.yaml'
    if not path.is_file():
        return None
    spec = importlib.util.spec_from_file_location('codepso_setup', SKILLS/'setup/scripts/setup.py')
    setup = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(setup)
    try:
        section = setup.parse(path.read_text(encoding='utf-8')).get('workspace')
    except setup.SetupError as error:
        raise CreateError(f'Error: {error}') from None
    if isinstance(section, dict) and section.get('migrated') == 'true':
        return section
    return None


def migrated_index(section):
    """docs/knowledge/index.md de un proyecto migrado, desde su plantilla."""
    text = MIGRATED_INDEX.read_text(encoding='utf-8')
    text = text.split('```markdown\n', 1)[1].split('\n```', 1)[0] + '\n'
    return text.replace('<id>', section.get('id', '')).replace('<repository>', section.get('repository', ''))


def ignored(root):
    """Carpetas que git no guardaría; vacío si no hay git o repositorio."""
    found = []
    for folder, sample in TRACKED.items():
        try:
            result = subprocess.run(
                ['git', '-C', str(root), 'check-ignore', '-q', sample], capture_output=True)
        except OSError:
            return []
        if result.returncode == 0:
            found.append(folder)
    return found


def plan_new(root, relative, content, changes, notices):
    path = target(root, relative)
    obstacle = blocked(root, path)
    if obstacle:
        notices.append(f'{obstacle}: no es una carpeta; no se crea {relative}')
    elif path.is_symlink() or path.exists():
        if path.is_dir() or not path.exists():
            notices.append(f'{relative}: ya existe y no es un archivo; no se toca')
    else:
        changes.append(('crear', path, content))


def plan(root, name, update_sync=False):
    """Devuelve (cambios, avisos) sin escribir."""
    changes, notices = [], []
    docs = target(root, 'docs')
    if docs.exists() and not docs.is_dir():
        raise CreateError('docs no es una carpeta')
    existing = docs.is_dir() and any(item.name not in IGNORED for item in docs.iterdir())
    templates = ASSETS/'docs'
    indexes = {source.relative_to(templates).as_posix(): source
               for source in sorted(templates.rglob('*')) if source.is_file()}
    if own(root):
        indexes = {relative: source for relative, source in indexes.items()
                   if not relative.startswith(OWN_SKIPS)}
    section = migrated(root)
    if section:
        indexes = {relative: source for relative, source in indexes.items()
                   if not relative.startswith('knowledge/') or relative == 'knowledge/index.md'}
    complete = all((docs/relative).is_file() for relative in indexes)
    # Documentos propios, distintos de una base ya creada.
    foreign = existing and not complete
    if complete:
        notices.append('la documentación base ya existe')
    elif foreign:
        notices.append('docs/ ya tiene documentos: solo se crean los índices que faltan, '
                       'los demás no se tocan; pásalos a docs/triage/ con okf-organize')
    # La estructura base siempre se completa; los archivos existentes no se tocan.
    for relative, source in indexes.items():
        content = source.read_text(encoding='utf-8')
        if relative == 'index.md':
            content = content.replace('<Nombre del proyecto>', name)
            if workspace(root):
                content = content.rstrip('\n') + '\n- [Catalog](catalog.md)\n'
        elif relative == 'knowledge/index.md' and section:
            content = migrated_index(section)
        plan_new(root, 'docs/' + relative, content, changes, notices)

    before = len(changes), len(notices)
    for relative in KEPT:
        folder = target(root, relative)
        # Una carpeta enlazada o con contenido no necesita .gitkeep.
        if folder.is_symlink() and folder.is_dir():
            continue
        if folder.is_dir() and any(folder.iterdir()):
            continue
        plan_new(root, relative + '/.gitkeep', '', changes, notices)

    source = (ASSETS/'sync_agents.py').read_text(encoding='utf-8')
    script = target(root, SYNC)
    if script.is_file() and script.read_text(encoding='utf-8', errors='replace') != source:
        if update_sync:
            changes.append(('actualizar', script, source))
        else:
            notices.append(f'{SYNC}: es distinto al del plugin; --update-sync lo reemplaza')
    else:
        plan_new(root, SYNC, source, changes, notices)
    if before == (len(changes), len(notices)):
        notices.append('las carpetas de agentes y sync_agents.py ya existen')
    notices += [f'git ignora {folder}: sus archivos no se guardarán en el repositorio'
                for folder in ignored(root)]
    return changes, notices


def create(root, name=None, check=False, update_sync=False):
    """Devuelve (cambios, avisos). Con check no escribe nada."""
    root = Path(root).resolve()
    if not root.is_dir():
        raise CreateError(f'no existe el proyecto: {root}')
    name = name or root.name.replace('-', ' ').replace('_', ' ').capitalize()
    changes, notices = plan(root, name, update_sync)
    catalog = []
    if workspace(root):
        module = catalog_module()
        try:
            # Comprueba el workspace antes de escribir nada.
            module.plan(root)
        except module.CatalogError as error:
            raise CreateError(f'Error: {error}') from None
    if not check:
        for _, path, content in changes:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding='utf-8', newline='\n')
    if workspace(root):
        catalog, _ = module.catalog(root, check)
    lines = [f'{action} {path.relative_to(root).as_posix()}' for action, path, _ in changes]
    return lines + [line for line in catalog if line not in lines], notices


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--name', help='título de docs/index.md')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    parser.add_argument('--update-sync', action='store_true', help='reemplaza un sync_agents.py distinto')
    args = parser.parse_args()
    try:
        changes, notices = create(args.root, args.name, args.check, args.update_sync)
    except (CreateError, OSError, UnicodeDecodeError) as error:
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
