"""Genera docs/catalog.md de un workspace a partir de .codepso/workspace.yml.

Uso: python3 catalog.py --root <workspace> [--check]
     python3 catalog.py --root <workspace> --projects web,backend [--require-cloned]

Lee solo schema_version, workspace y repositories de .codepso/workspace.yml, la tabla
Componentes de docs/knowledge/architecture.md y la línea Proyectos de cada feature. Nunca
lee projects/, así que el resultado no depende de qué proyectos estén clonados.
Crea docs/catalog.md si falta, lo enlaza desde docs/index.md y reescribe solo el bloque
entre BEGIN y END y, en Relaciones, el enlace a architecture.md, que solo aparece si ese archivo
existe. Si encuentra un error, no escribe nada. Con --check solo informa.

Con --projects comprueba que cada clave esté en workspace.yml y muestra su path y si está
clonado en projects/<path>/. No escribe nada. Con --require-cloned, falla si falta alguno.
"""
import argparse
from pathlib import Path, PurePosixPath
import re
import sys

TEMPLATE = Path(__file__).resolve().parents[3]/'knowledge/okf/templates/catalog-template.md'
BEGIN = '<!-- BEGIN:codepso-compass:catalog -->'
END = '<!-- END:codepso-compass:catalog -->'
WORKSPACE = '.codepso/workspace.yml'
KEY = re.compile(r'([A-Za-z0-9_.-]+):(?:[ \t]+(.*))?$')
PENDING = 'Pendiente'
ARCHITECTURE = '[Architecture](knowledge/architecture.md)'
# Primera línea de Relaciones: con enlace, o pendiente en español o en inglés.
RELATIONS = re.compile(r'^(.+: )(' + re.escape(ARCHITECTURE) + r'|Pendiente|Pending)\.$')


class CatalogError(Exception):
    pass


def value(raw):
    """Texto de un valor simple, sin comillas ni comentario final."""
    raw = raw.strip()
    if raw[:1] in ('"', "'"):
        end = raw.find(raw[0], 1)
        return raw[1:end] if end > 0 else raw[1:]
    return re.split(r'\s+#', raw, maxsplit=1)[0].strip()


def parse(text):
    """Lee las secciones schema_version, workspace y repositories; salta las demás."""
    data = {'workspace': {}, 'repositories': {}}
    section = current = None
    levels = []
    for number, line in enumerate(text.splitlines(), 1):
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        indent = len(line) - len(line.lstrip(' '))
        stripped = line.strip()
        if indent == 0:
            found = KEY.match(stripped)
            section, current, levels = None, None, []
            if not found:
                continue
            key, raw = found.group(1), found.group(2)
            if key == 'schema_version':
                data['schema_version'] = value(raw or '')
            elif key in ('workspace', 'repositories'):
                section = key
            continue
        if section is None:
            continue
        if not levels:
            levels.append(indent)
        level = 0 if indent == levels[0] else 1
        found = KEY.match(stripped)
        where = f'{WORKSPACE}, línea {number}'
        if not found and level == 1:
            continue
        if not found:
            raise CatalogError(f'{where}: formato no admitido')
        key, raw = found.group(1), found.group(2)
        if section == 'workspace':
            if level == 0:
                data['workspace'][key] = value(raw or '')
            continue
        if level == 0:
            if key in data['repositories']:
                raise CatalogError(f'{where}: el proyecto «{key}» está repetido')
            data['repositories'][key] = {}
            current = key
        elif current is not None and indent > levels[0]:
            data['repositories'][current][key] = value(raw or '')
    return data


def read_workspace(root):
    """Proyectos del workspace, en su orden: [(clave, repositorio, path)]."""
    path = root/WORKSPACE
    if not path.is_file():
        raise CatalogError(f'no existe {WORKSPACE}: esta carpeta no es un workspace')
    data = parse(path.read_text(encoding='utf-8'))
    if data.get('schema_version') != '1':
        raise CatalogError(f'{WORKSPACE}: schema_version debe ser 1')
    for key in ('id', 'name', 'repository'):
        if not data['workspace'].get(key):
            raise CatalogError(f'{WORKSPACE}: falta workspace.{key}')
    if not data['repositories']:
        raise CatalogError(f'{WORKSPACE}: repositories no tiene proyectos')
    projects, paths = [], {}
    for key, fields in data['repositories'].items():
        for field in ('repository', 'path'):
            if not fields.get(field):
                raise CatalogError(f'{WORKSPACE}: falta repositories.{key}.{field}')
        relative = PurePosixPath(fields['path'])
        if relative.is_absolute() or '..' in relative.parts or str(relative) in ('', '.'):
            raise CatalogError(f'{WORKSPACE}: repositories.{key}.path debe ser una carpeta '
                               f'dentro de projects/, como {key}')
        if str(relative) in paths:
            raise CatalogError(f'{WORKSPACE}: {paths[str(relative)]} y {key} usan el mismo '
                               f'path: {relative}')
        paths[str(relative)] = key
        projects.append((key, fields['repository'], str(relative)))
    return projects


def responsibilities(root):
    """Responsabilidad de cada componente, de la tabla Componentes de architecture.md."""
    path = root/'docs/knowledge/architecture.md'
    if not path.is_file():
        return {}
    found, inside = {}, False
    for line in path.read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            inside = line[3:].strip() == 'Componentes'
            continue
        if not inside or not line.lstrip().startswith('|'):
            continue
        cells = [cell.strip() for cell in line.strip().strip('|').split('|')]
        if len(cells) < 2 or cells[0] in ('Componente', '') or set(cells[0]) <= set('-: '):
            continue
        found.setdefault(cells[0], cells[1] or PENDING)
    return found


def features(root):
    """Features del workspace: [(título, archivo, [proyectos])]."""
    folder = root/'docs/knowledge/features'
    found = []
    for path in sorted(folder.glob('*.md')) if folder.is_dir() else []:
        title, projects = path.stem, []
        for line in path.read_text(encoding='utf-8').splitlines():
            if line.startswith('# ') and title == path.stem:
                title = line[2:].strip()
            elif line.startswith('**Proyectos:**'):
                projects = [item.strip() for item in line[len('**Proyectos:**'):].split(',')
                            if item.strip()]
        found.append((title, path.name, projects))
    return found


def block(root):
    """Contenido del bloque del catálogo y el resumen por proyecto."""
    projects = read_workspace(root)
    keys = {key for key, _, _ in projects}
    found = features(root)
    for _, name, named in found:
        for key in named:
            if key not in keys:
                raise CatalogError(f'docs/knowledge/features/{name} nombra el proyecto «{key}», '
                                   f'que no está en {WORKSPACE}')
    roles = responsibilities(root)
    sections, summary = [], []
    for key, repository, path in projects:
        own = sorted((item for item in found if key in item[2]),
                     key=lambda item: (item[0].casefold(), item[1]))
        links = ', '.join(f'[{title}](knowledge/features/{name})' for title, name, _ in own)
        sections.append(f'## {key}\n\n'
                        f'- **Repositorio:** {repository}\n'
                        f'- **Responsabilidad:** {roles.get(key, PENDING)}\n'
                        f'- **Features:** {links or PENDING}\n'
                        f'- **Código:** [projects/{path}](../projects/{path}/)')
        summary.append((key, ', '.join(title for title, _, _ in own) or PENDING))
    return '\n\n'.join(sections), summary


def template():
    """Contenido inicial de docs/catalog.md, de su plantilla."""
    text = TEMPLATE.read_text(encoding='utf-8')
    return text.split('```markdown\n', 1)[1].split('\n```', 1)[0] + '\n'


def render(text, content):
    """Reemplaza el bloque del catálogo en el texto de catalog.md."""
    lines = text.splitlines()
    if lines.count(BEGIN) != 1 or lines.count(END) != 1 or lines.index(BEGIN) > lines.index(END):
        raise CatalogError(f'docs/catalog.md debe tener una vez {BEGIN} y, después, {END}')
    start, end = lines.index(BEGIN), lines.index(END)
    return '\n'.join(lines[:start + 1] + content.splitlines() + lines[end:]) + '\n'


def relations(text, exists):
    """Enlaza architecture.md en la primera línea de Relaciones solo si existe."""
    lines = text.splitlines()
    after = [number for number in range(lines.index(END) + 1, len(lines)) if lines[number].strip()]
    if len(after) < 2 or not lines[after[0]].startswith('## '):
        return text
    found = RELATIONS.match(lines[after[1]])
    if found is None or exists == (found.group(2) == ARCHITECTURE):
        return text
    lines[after[1]] = f'{found.group(1)}{ARCHITECTURE if exists else PENDING}.'
    return '\n'.join(lines) + '\n'


def linked(text):
    return any(re.search(r'\]\((\./)?catalog\.md\)', line) for line in text.splitlines())


def plan(root):
    """Cambios sin escribir: [(acción, ruta, contenido)] y el resumen."""
    content, summary = block(root)
    changes = []
    catalog = root/'docs/catalog.md'
    current = catalog.read_text(encoding='utf-8') if catalog.is_file() else None
    wanted = relations(render(current if current is not None else template(), content),
                       (root/'docs/knowledge/architecture.md').is_file())
    if current is None:
        changes.append(('crear', catalog, wanted))
    elif current != wanted:
        changes.append(('actualizar', catalog, wanted))
    index = root/'docs/index.md'
    if index.is_file():
        text = index.read_text(encoding='utf-8')
        if not linked(text):
            changes.append(('enlazar el catálogo en', index,
                            text.rstrip('\n') + '\n- [Catalog](catalog.md)\n'))
    return changes, summary


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(content, encoding='utf-8', newline='\n')
    temporary.replace(path)


def catalog(root, check=False):
    """Genera el catálogo. Devuelve (cambios, resumen)."""
    root = Path(root).resolve()
    changes, summary = plan(root)
    if not check:
        for _, path, content in changes:
            write(path, content)
    return [f'{action} {path.relative_to(root).as_posix()}' for action, path, _ in changes], summary


def projects(root, keys, require_cloned=False):
    """Comprueba claves del workspace. Devuelve [(clave, path, clonado)]."""
    root = Path(root).resolve()
    known = {key: path for key, _, path in read_workspace(root)}
    wanted = [key.strip() for key in keys.split(',') if key.strip()]
    if not wanted:
        raise CatalogError('--projects necesita al menos una clave, como web,backend')
    found = []
    for key in wanted:
        if key not in known:
            raise CatalogError(f'el proyecto «{key}» no está en {WORKSPACE}')
        cloned = (root/'projects'/known[key]).is_dir()
        if require_cloned and not cloned:
            raise CatalogError(f'El proyecto `{key}` no está en `projects/{known[key]}`. '
                               f'Clónalo antes de implementar')
        found.append((key, known[key], cloned))
    return found


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del workspace')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    parser.add_argument('--projects', help='claves separadas por comas; solo comprueba')
    parser.add_argument('--require-cloned', action='store_true',
                        help='con --projects, falla si falta algún proyecto en projects/')
    args = parser.parse_args()
    if args.require_cloned and args.projects is None:
        parser.error('--require-cloned solo se usa con --projects')
    if args.projects is not None:
        try:
            found = projects(args.root, args.projects, args.require_cloned)
        except (CatalogError, OSError, UnicodeDecodeError) as error:
            print(f'Error: {error}', file=sys.stderr)
            return 1
        width = max(len(key) for key, _, _ in found)
        folder = max(len(path) for _, path, _ in found) + len('projects/')
        for key, path, cloned in found:
            print(f'{key.ljust(width)}  {("projects/" + path).ljust(folder)}  '
                  f'{"clonado" if cloned else "no clonado"}')
        return 0
    try:
        changes, summary = catalog(args.root, args.check)
    except (CatalogError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    for line in changes:
        print(('pendiente: ' if args.check else '') + line)
    print(f'Catálogo {"comprobado" if args.check else "actualizado"}: {len(summary)} proyectos')
    width = max(len(key) for key, _ in summary)
    for key, names in summary:
        print(f'  {key.ljust(width)}  {names}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
