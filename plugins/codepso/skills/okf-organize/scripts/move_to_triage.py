"""Pasa a docs/triage/ la documentación anterior a Compass y actualiza sus referencias.

Uso: python3 move_to_triage.py --root <proyecto> [--check] [--mode all|adopt]

Modos:
  all    mueve todo lo que hay en docs/, salvo rules.md.
  adopt  deja en su lugar lo que ya se llama como la estructura de Compass
         (index.md, automation, changes, knowledge, research, resources) y mueve lo demás.
Si docs/ ya tiene la estructura de Compass, los dos modos conservan sus carpetas.

Con --check y sin --mode compara los dos modos; con --check solo informa. Para aplicar
hace falta --mode. Nunca sobrescribe: si un destino ya existe, se detiene. No cambia
los archivos de historial, como CHANGELOG.md: solo informa sus referencias.

Las rutas de los bloques de Compass (BEGIN:codepso-compass ... END:codepso-compass) y de
los archivos del plugin de Compass describen la estructura de cualquier proyecto: no se
cambian. Una ruta escrita como texto se cambia solo si existe en el proyecto.
"""
import argparse
import json
import os
from pathlib import Path, PurePosixPath
import posixpath
import re
import subprocess
import sys

KEEP = {'rules.md', 'triage', '.DS_Store', '.gitkeep'}
# Rutas de la estructura de Compass: se conservan solo si docs/ ya está preparada.
COMPASS = {'index.md', 'automation', 'changes', 'knowledge', 'research', 'resources'}
# Índices que crea okf-create: si existen, docs/ ya está preparada.
BASE = ('index.md', 'knowledge/index.md', 'changes/index.md')
# Historial: sus referencias se informan, pero no se reescriben.
HISTORY = {'changelog.md', 'changes.md', 'history.md'}
# Archivos con instrucciones para agentes.
INSTRUCTIONS = ('AGENTS.md', 'CLAUDE.md')
INSTRUCTION_FOLDERS = ('.agents/', '.claude/', '.codex/', '.cursor/', '.github/')
KINDS = ('código', 'instrucciones', 'documento', 'historial')
MODES = ('all', 'adopt')
SKIP = {'.git', 'node_modules', '.venv', 'venv', '__pycache__'}
GENERATORS = ('mkdocs.yml', 'mkdocs.yaml', 'docusaurus.config.js', 'docusaurus.config.ts', '_config.yml')
LINK = re.compile(r'(\]\()(<?)([^)\s>]+)(>?)')
EXTERNAL = re.compile(r'[A-Za-z][A-Za-z0-9+.-]*:|#|/')
TEMPLATE = Path(__file__).resolve().parents[2]/'okf-create/assets/docs/triage/index.md'
LIMIT = 2_000_000
# Bloques que escribe Compass: describen su estructura, no los documentos del proyecto.
BLOCK = re.compile(r'<!-- BEGIN:codepso-compass:[\w-]+ -->.*?<!-- END:codepso-compass:[\w-]+ -->', re.S)
MANIFESTS = ('.claude-plugin/plugin.json', '.codex-plugin/plugin.json')
PLUGIN = 'codepso'
# El índice de triage ocupa docs/triage/index.md: el índice anterior cambia de nombre.
RENAMED = {'index.md': 'legacy-index.md'}


class TriageError(Exception):
    pass


def prepared(docs):
    """docs/ ya tiene la estructura de Compass."""
    return all((docs/name).is_file() for name in BASE)


def candidates(root, mode='all'):
    docs = root/'docs'
    if not docs.is_dir():
        return []
    keep = KEEP | (COMPASS if prepared(docs) or mode == 'adopt' else set())
    return sorted(item.name for item in docs.iterdir() if item.name not in keep)


def project_files(root):
    """Archivos del proyecto, sin los que git ignora."""
    result = subprocess.run(['git', '-C', str(root), 'ls-files', '-co', '--exclude-standard', '-z'],
                            capture_output=True)
    if result.returncode == 0:
        files = [root/name for name in result.stdout.decode('utf-8', 'replace').split('\0') if name]
    else:
        files = []
        for folder, dirs, names in os.walk(root):
            dirs[:] = [name for name in dirs if name not in SKIP]
            files += [Path(folder)/name for name in names]
    return sorted(path for path in files if path.is_file() and not path.is_symlink())


def compass_plugins(files, root):
    """Carpetas del proyecto que contienen el plugin de Compass."""
    folders = set()
    for path in files:
        rel = path.relative_to(root).as_posix()
        manifest = next((m for m in MANIFESTS if rel == m or rel.endswith('/' + m)), None)
        if not manifest:
            continue
        try:
            name = json.loads(path.read_text(encoding='utf-8')).get('name')
        except (OSError, ValueError, AttributeError):
            continue
        if name == PLUGIN:
            folders.add(rel[:-len(manifest)].rstrip('/'))
    return sorted(folders)


def inside(rel, folders):
    return any(not folder or rel.startswith(folder + '/') for folder in folders)


def protected(text):
    """Devuelve una función que indica si una posición está en un bloque de Compass."""
    spans = [match.span() for match in BLOCK.finditer(text)]
    return lambda index: any(start <= index < end for start, end in spans)


def text_of(path):
    if path.stat().st_size > LIMIT:
        return None
    data = path.read_bytes()
    if b'\0' in data:
        return None
    try:
        return data.decode('utf-8')
    except UnicodeDecodeError:
        return None


def destination(name):
    return RENAMED.get(name, name)


def mover(names):
    """Ruta nueva de una ruta relativa al proyecto."""
    def new(rel):
        for name in names:
            old = 'docs/' + name
            if rel == old or rel.startswith(old + '/'):
                return 'docs/triage/' + destination(name) + rel[len(old):]
        return rel
    return new


def line_of(text, index):
    return text.count('\n', 0, index) + 1


def kind_of(rel, markdown):
    """Tipo de archivo que contiene una referencia."""
    name = PurePosixPath(rel).name
    if name.lower() in HISTORY:
        return 'historial'
    if not markdown:
        return 'código'
    if name in INSTRUCTIONS or rel.startswith(INSTRUCTION_FOLDERS):
        return 'instrucciones'
    return 'documento'


def rewrite_links(rel, text, new, references, kind):
    """Actualiza los enlaces relativos de un Markdown."""
    folder = posixpath.dirname(rel)
    moved_source = new(rel) != rel
    in_block = protected(text)

    def replace(match):
        target = match.group(3)
        if EXTERNAL.match(target) or in_block(match.start()):
            return match.group(0)
        path, rest = re.match(r'([^#?]*)(.*)', target).groups()
        if not path:
            return match.group(0)
        old_target = posixpath.normpath(posixpath.join(folder, path))
        if old_target.startswith('..'):
            return match.group(0)
        new_target = new(old_target)
        if not moved_source and new_target == old_target:
            return match.group(0)
        link = posixpath.relpath(new_target, posixpath.dirname(new(rel)))
        if path.endswith('/'):
            link += '/'
        if link == path:
            return match.group(0)
        if not moved_source:
            references.append((kind, rel, line_of(text, match.start()), path, link + rest))
        return match.group(1) + match.group(2) + link + rest + match.group(4)

    return LINK.sub(replace, text)


def rewrite_paths(rel, text, names, references, kind, root):
    """Actualiza las rutas docs/<nombre> escritas como texto, en cualquier archivo.

    Solo cambia las que existen en el proyecto: las demás son ejemplos o rutas genéricas.
    """
    moved_source = mover(names)(rel) != rel
    for name in names:
        # Un punto final de frase no forma parte de la ruta.
        pattern = re.compile(r'(?<![\w.\-/])((?:\./)?)docs/' + re.escape(name)
                             + r'(?![\w\-]|\.[\w\-])((?:/[\w\-]+(?:\.[\w\-]+)*)*)')
        found = []
        in_block = protected(text)

        def replace(match):
            if in_block(match.start()) or not (root/'docs'/(name + match.group(2))).exists():
                return match.group(0)
            updated = match.group(1) + 'docs/triage/' + destination(name) + match.group(2)
            found.append((match.start(), match.group(0), updated))
            return updated

        updated_text = pattern.sub(replace, text)
        if not moved_source:
            references += [(kind, rel, line_of(text, start), old, new)
                           for start, old, new in found]
        text = updated_text
    return text


def title(path, fallback):
    if path.suffix == '.md' and path.is_file():
        for line in path.read_text(encoding='utf-8', errors='replace').splitlines():
            if line.startswith('# '):
                return line[2:].strip()
    return fallback


def index_entries(docs, names, current):
    lines = []
    for name in names:
        item, target = docs/name, destination(name)
        if item.is_dir():
            href = f'{target}/index.md' if (item/'index.md').is_file() else f'{target}/'
            text = title(item/'index.md', target)
        else:
            href, text = target, title(item, target)
        if f']({href})' not in current:
            lines.append(f'- [{text}]({href})')
    return lines


def append(text, lines):
    separator = '\n' if not re.search(r'\n- \[', text) else ''
    return text.rstrip('\n') + '\n' + separator + '\n'.join(lines) + '\n'


def plan(root, mode='all'):
    """Devuelve (movimientos, referencias, escrituras, avisos) sin escribir."""
    docs = root/'docs'
    names = candidates(root, mode)
    if not names:
        return [], [], {}, []
    new = mover(names)
    triage = docs/'triage'
    if triage.exists() and not triage.is_dir():
        raise TriageError('docs/triage no es una carpeta')
    moves = [(f'docs/{name}', new(f'docs/{name}')) for name in names]
    taken = [target for _, target in moves if (root/target).exists() or (root/target).is_symlink()]
    if taken:
        raise TriageError('ya existen: ' + ', '.join(taken))
    references, writes = [], {}
    files = project_files(root)
    plugins = compass_plugins(files, root)
    for path in files:
        rel = path.relative_to(root).as_posix()
        if inside(rel, plugins):
            continue
        text = text_of(path)
        if text is None:
            continue
        markdown = path.suffix.lower() in ('.md', '.markdown')
        kind = kind_of(rel, markdown)
        updated = rewrite_links(rel, text, new, references, kind) if markdown else text
        updated = rewrite_paths(rel, updated, names, references, kind, root)
        if updated != text and kind != 'historial':
            writes[rel] = updated

    index = triage/'index.md'
    current = index.read_text(encoding='utf-8') if index.is_file() else (
        TEMPLATE.read_text(encoding='utf-8') if TEMPLATE.is_file() else '# Triage\n')
    writes['docs/triage/index.md'] = append(current, index_entries(docs, names, current))
    main = docs/'index.md'
    if (prepared(docs) or mode == 'adopt') and main.is_file():
        text = writes.get('docs/index.md', main.read_text(encoding='utf-8'))
        if '](triage/index.md)' not in text:
            writes['docs/index.md'] = append(text, ['- [Triage](triage/index.md)'])

    notices = [f'{name}: un generador de sitios usa docs/; revisa su configuración'
               for name in GENERATORS if (root/name).is_file()]
    notices += [f'{folder or "."}: plugin de Compass; sus rutas no se cambian' for folder in plugins]
    return moves, references, writes, notices


def apply(root, moves, writes):
    (root/'docs/triage').mkdir(exist_ok=True)
    for old, new in moves:
        result = subprocess.run(['git', '-C', str(root), 'mv', old, new], capture_output=True)
        if result.returncode:
            (root/old).rename(root/new)
    for rel, text in writes.items():
        path = root/rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8', newline='')


def triage(root, check=False, mode='all'):
    """Devuelve (movimientos, referencias, escrituras, avisos). Con check no escribe."""
    root = Path(root).resolve()
    if not root.is_dir():
        raise TriageError(f'no existe el proyecto: {root}')
    if mode not in MODES:
        raise TriageError(f'modo desconocido: {mode}; usa all o adopt')
    moves, references, writes, notices = plan(root, mode)
    new = mover([PurePosixPath(old).name for old, _ in moves])
    if moves and not check:
        apply(root, moves, {new(rel): text for rel, text in writes.items()})
    index = root/'docs/triage/index.md'
    if not check and not moves and (root/'docs').is_dir() and not index.exists():
        # Marca que la organización ya se hizo, aunque el modo elegido no mueva nada.
        index.parent.mkdir(exist_ok=True)
        index.write_text(TEMPLATE.read_text(encoding='utf-8') if TEMPLATE.is_file() else '# Triage\n',
                         encoding='utf-8', newline='')
        writes = {'docs/triage/index.md': None}
    return moves, references, sorted(new(rel) for rel in writes), notices


def compare(root):
    """Planes de los dos modos, sin escribir."""
    return {mode: triage(root, check=True, mode=mode) for mode in MODES}


def report(moves, references, writes, notices, prefix=''):
    for kind in KINDS:
        for _, rel, line, old, new in (r for r in references if r[0] == kind):
            label = 'referencia en historial (no se cambia)' if kind == 'historial' else f'referencia desde {kind}'
            print(f'{prefix}{label}: {rel}:{line}: {old} -> {new}')
    for old, new in moves:
        print(f'{prefix}mover {old} -> {new}')
    for rel in writes:
        print(f'{prefix}actualizar {rel}')
    for line in notices:
        print(f'{prefix}aviso: {line}')


def summary(moves, references):
    counts = ', '.join(f'{kind} {sum(r[0] == kind for r in references)}' for kind in KINDS)
    return f'mueve {len(moves)}; referencias: {counts}'


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    parser.add_argument('--mode', choices=MODES, help='modo que se aplica')
    args = parser.parse_args()
    try:
        if not args.mode:
            if not args.check:
                raise TriageError('indica --mode all o --mode adopt para aplicar')
            plans = compare(args.root)
            if not any(result[0] for result in plans.values()):
                print('No hay documentos que pasar a docs/triage/.')
                return 0
            if plans['all'][:2] == plans['adopt'][:2]:
                plans = {'all': plans['all']}
                print('Los dos modos dan el mismo resultado.')
            for mode, result in plans.items():
                print(f'modo {mode}: {summary(*result[:2])}')
                report(*result, prefix='  ')
            return 0
        moves, references, writes, notices = triage(args.root, args.check, args.mode)
    except (TriageError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    if not moves:
        print('No hay documentos que pasar a docs/triage/.')
        return 0
    report(moves, references, writes, notices, 'pendiente: ' if args.check else '')
    return 0


if __name__ == '__main__':
    sys.exit(main())
