"""Pasa un quick-change a change completo.

Uso: python3 convert.py --root <proyecto> --change <carpeta> --reason <motivo>
                    [--branch <rama>] [--check]
Escribe discover.md con el objetivo, el motivo y todo el contenido de plan.md, crea los archivos que
faltan de un change completo con create_structure.py, quita el tipo del overview.md, deja el stage en
Discover y al final elimina plan.md. No toca el historial de changes, las ramas ni el código.
--branch es la rama con trabajo sin fusionar. Si el plan no tiene la línea **Proyectos:**, se lee de
esa rama, donde están marcadas las tareas terminadas. En un workspace, la rama está en los proyectos
y el plan se lee del workspace.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]
PROJECTS = '**Proyectos:**'
TASK = re.compile(r'^- \[[ x]\] T-\d+\s+—\s+(.+?)(?:\s+\(P\d+(?:,\s*P\d+)*\))?\s*$')

spec = importlib.util.spec_from_file_location('sdd_create', SKILLS/'sdd-start/scripts/create_structure.py')
structure = importlib.util.module_from_spec(spec)
spec.loader.exec_module(structure)


class ConvertError(Exception):
    pass


def git(root, *args):
    """Salida de git sin cambios, o None si falla."""
    try:
        result = subprocess.run(['git', '-C', str(root), *args], capture_output=True,
                                encoding='utf-8', errors='replace')
    except OSError:
        return None
    return result.stdout if result.returncode == 0 else None


def unmerged(root, change):
    """Ramas `<tipo>/<change>`, locales o remotas, con trabajo sin fusionar en la rama actual."""
    refs = git(root, 'for-each-ref', '--format=%(refname)', '--no-merged', 'HEAD',
               'refs/heads', 'refs/remotes') or ''
    names = (re.sub(r'^refs/(heads|remotes/[^/]+)/', '', ref) for ref in refs.splitlines())
    return sorted({name for name in names if re.fullmatch(r'[^/]+/' + re.escape(change), name)})


def plan_of(root, change, branch):
    """Texto vigente del plan: el de la rama de trabajo, si el plan se programa en este repositorio."""
    relative = f'docs/changes/{change}/plan.md'
    path = root/relative
    if not path.is_file():
        raise ConvertError(f'no existe {relative}')
    text = path.read_text(encoding='utf-8')
    if any(line.startswith(PROJECTS) for line in text.splitlines()):
        return text
    if not branch:
        pending = unmerged(root, change)
        if pending:
            raise ConvertError(f'hay trabajo sin fusionar en `{pending[0]}`: agrega --branch {pending[0]}')
        return text
    if git(root, 'status', '--porcelain', '--', relative):
        raise ConvertError(f'{relative} tiene cambios sin commit: haz el commit antes de convertir')
    for ref in (f'refs/heads/{branch}', f'refs/remotes/origin/{branch}'):
        found = git(root, 'show', f'{ref}:./{relative}')
        if found is not None:
            return found
    raise ConvertError(f'la rama `{branch}` no existe o no tiene {relative}')


def affected(text, default):
    """Filas de «Proyectos afectados»: [(proyecto, títulos de sus tareas)]."""
    rows, project, fence = {}, None, False
    for line in text.splitlines():
        if line.lstrip().startswith('```'):
            fence = not fence
        if fence:
            continue
        match = TASK.match(line)
        if line.startswith(PROJECTS):
            rows = {key.strip(): [] for key in line[len(PROJECTS):].split(',') if key.strip()}
        elif line.startswith('### '):
            project = line[4:].strip()
        elif match:
            rows.setdefault(project if project in rows else default, []).append(match.group(1).rstrip('.'))
    return list((rows or {default: []}).items())


def discover(text, objective, reason, branch, default):
    """Contenido de discover.md: lo propio de Discover y después el plan, sin cambios."""
    table = ['| Proyecto | Cambios |', '| --- | --- |']
    for project, titles in affected(text, default):
        changes = '. '.join(titles) + '.' if titles else 'Pendiente'
        table.append(f'| {project} | ' + changes.replace('|', '\\|') + ' |')
    origin = ['Este change empezó como quick-change. Las secciones siguientes son su plan, con las tareas '
              'terminadas marcadas con `- [x]`.', '', f'**Motivo:** {reason}']
    if branch:
        origin += ['', f'**Rama:** `{branch}`, sin fusionar']
    body = [line for line in text.splitlines() if line != '# Plan' and not line.startswith(PROJECTS)]
    parts = ['# Discover', '## Objetivo', objective, '## Proyectos afectados', '\n'.join(table),
             '## Paso a change completo', '\n'.join(origin), '\n'.join(body).strip('\n')]
    return re.sub(r'\n{3,}', '\n\n', '\n\n'.join(part for part in parts[:-1] if part)) \
        + ('\n\n' + parts[-1] if parts[-1] else '') + '\n'


def overview_of(text, change):
    """(overview.md de un change completo, objetivo)."""
    if structure.QUICK not in text.splitlines():
        raise ConvertError(f'`{change}` ya es un change completo')
    template = structure.block(SKILLS/'sdd-start/assets/overview-template.md')
    releases = template[template.index('## Releases\n'):].replace('<nombre-de-la-carpeta>', change)
    if '**Stage Status:** Pendiente de workspace' in text.splitlines():
        raise ConvertError(f'`{change}` ya está cerrado y espera pasar al workspace')
    text = text.replace(structure.QUICK + '\n\n', '', 1).replace(structure.QUICK + '\n', '', 1)
    for name, value in (('Stage', 'Discover'), ('Stage Status', 'En progreso')):
        text, count = re.subn(rf'^\*\*{name}:\*\*.*$', f'**{name}:** {value}', text, count=1, flags=re.M)
        if not count:
            raise ConvertError(f'falta la línea **{name}:** en el overview.md')
    found = re.search(r'^## Objetivo\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    if not found or not found.group(1).strip():
        raise ConvertError('falta el objetivo en el overview.md')
    return text.rstrip('\n') + '\n\n' + releases, found.group(1).strip()


def index_of(text):
    """index.md con Discover después de Overview, sin el plan y con los enlaces de un change completo."""
    lines = [line for line in text.splitlines() if '](plan.md)' not in line]
    position = next((i for i, line in enumerate(lines) if '](overview.md)' in line), len(lines) - 1)
    lines.insert(position + 1, '- [Discover](discover.md)')
    text = '\n'.join(lines) + '\n'
    return structure.append(text, structure.link_lines(text, structure.LINKS))


def convert(root, change, reason, branch=None, check=False):
    """Devuelve las acciones. Con check no escribe nada."""
    root = Path(root).resolve()
    if not structure.NAME.fullmatch(change or ''):
        raise ConvertError(f'nombre de carpeta no válido: {change!r}')
    reason = ' '.join((reason or '').split())
    if not reason:
        raise ConvertError('falta el motivo de la conversión en --reason')
    folder = structure.target(root, f'docs/changes/{change}')
    for name in ('overview.md', 'index.md'):
        if not (folder/name).is_file():
            raise ConvertError(f'no existe docs/changes/{change}/{name}')
    overview, objective = overview_of((folder/'overview.md').read_text(encoding='utf-8'), change)
    if (folder/'discover.md').exists():
        raise ConvertError(f'docs/changes/{change}/discover.md ya existe')
    branch = re.sub(r'^origin/', '', branch) if branch else None
    plan = plan_of(root, change, branch)
    changes = [('crear', 'discover.md', discover(plan, objective, reason, branch, root.name))]
    changes += [('crear', name, content) for name, content in structure.full_files()
                if not (folder/name).exists()]
    changes += [('actualizar', 'overview.md', overview),
                ('actualizar', 'index.md', index_of((folder/'index.md').read_text(encoding='utf-8')))]
    if not check:
        for _, name, content in changes:
            (folder/name).parent.mkdir(parents=True, exist_ok=True)
            (folder/name).write_text(content, encoding='utf-8', newline='\n')
        (folder/'plan.md').unlink()
    return [f'{action} docs/changes/{change}/{name}' for action, name, _ in changes] \
        + [f'eliminar docs/changes/{change}/plan.md']


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--change', required=True, help='carpeta del quick-change en docs/changes/')
    parser.add_argument('--reason', required=True, help='por qué deja de ser un quick-change')
    parser.add_argument('--branch', help='rama con trabajo sin fusionar')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    args = parser.parse_args()
    try:
        actions = convert(args.root, args.change, args.reason, args.branch, args.check)
    except (ConvertError, structure.NewError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    for line in actions:
        print(('pendiente: ' if args.check else '') + line)
    return 0


if __name__ == '__main__':
    sys.exit(main())
