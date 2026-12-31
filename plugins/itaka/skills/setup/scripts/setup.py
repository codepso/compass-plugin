"""Configura Itaka en un proyecto.

Uso: python3 setup.py --root <proyecto> --language <código> --code-language <código>
                       [--changes-language <código>] [--own-knowledge] [--check]

Antes, comprueba con repository.py que la carpeta sea la raíz de su repositorio y que haya git y
GitHub CLI. Crea o completa .itaka/config.yaml, crea docs/rules.md y .itaka/rules.md, los enlaza
desde el AGENTS.md raíz y CLAUDE.md, e indica el siguiente paso. Solo reemplaza .itaka/rules.md, que
es de Itaka; en lo demás agrega lo que falta. Con --check solo informa.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import sys

ASSETS = Path(__file__).resolve().parents[1]/'assets'
CODE = re.compile(r'[a-z]{2}(-[A-Z]{2})?')
KEY = re.compile(r'([a-z_]+):(?:[ \t]+(.*))?$')
BEGIN = '<!-- BEGIN:itaka:root -->'
# Índices que crea okf-create: si existen, la base documental está completa.
BASE = ('index.md', 'knowledge/index.md', 'changes/index.md')
# Lo que crea Itaka en docs/knowledge/. Cualquier otra cosa es documentación propia del proyecto.
KNOWLEDGE = {'index.md', 'overview.md', 'architecture.md', 'roles.md', 'integrations.md',
             'debt.md', 'features', '.gitkeep', '.DS_Store'}


class SetupError(Exception):
    pass


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


repository = load('itaka_repository', Path(__file__).resolve().parent/'repository.py')


def target(root, relative):
    """Ruta de destino, siempre dentro del proyecto."""
    path = root/relative
    if not path.resolve().is_relative_to(root):
        raise SetupError(f'{relative} apunta fuera del proyecto')
    return path


def value(text, where):
    text = text.split(' #', 1)[0].strip()
    if text[:1] in ('"', "'"):
        if len(text) < 2 or text[-1] != text[0]:
            raise SetupError(f'{where}: comillas mal cerradas')
        text = text[1:-1]
    return text


def parse(text):
    """Lee el formato de config.yaml: claves simples, grupos de un nivel y listas dentro de un grupo."""
    data, group, items = {}, None, None
    for number, line in enumerate(text.splitlines(), 1):
        where = f'.itaka/config.yaml, línea {number}'
        if not line.strip() or line.lstrip().startswith('#'):
            continue
        indented = line.startswith((' ', '\t'))
        if indented and line.strip().startswith('- ') and items is not None:
            data[group][items].append(value(line.strip()[2:], where))
            continue
        found = KEY.match(line.strip())
        if not found:
            raise SetupError(f'{where}: formato no admitido')
        key, raw = found.group(1), found.group(2)
        if indented:
            if group is None:
                raise SetupError(f'{where}: sangría inesperada')
            if key in data[group]:
                raise SetupError(f'{where}: clave repetida {group}.{key}')
            if raw is None or not raw.strip():
                data[group][key], items = [], key
            else:
                data[group][key], items = value(raw, where), None
            continue
        items = None
        if key in data:
            raise SetupError(f'{where}: clave repetida {key}')
        if raw is None or not raw.strip() or raw.strip().startswith('#'):
            data[key], group = {}, key
        else:
            data[key], group = value(raw, where), None
    return data


def validate(data):
    """Comprueba los datos con las reglas de config.schema.json."""
    if data.get('schema_version') != '1':
        raise SetupError('.itaka/config.yaml: schema_version debe ser 1')
    unknown = set(data) - {'schema_version', 'language', 'knowledge', 'workspace'}
    if unknown:
        raise SetupError('.itaka/config.yaml: claves desconocidas: ' + ', '.join(sorted(unknown)))
    knowledge = data.get('knowledge')
    if knowledge is not None and knowledge != {'layout': 'own'}:
        raise SetupError('.itaka/config.yaml: knowledge solo admite layout: own; por ejemplo:\n'
                         'knowledge:\n  layout: own')
    check_workspace(data.get('workspace'))
    language = data.get('language')
    if language is None:
        return
    if not isinstance(language, dict):
        raise SetupError('.itaka/config.yaml: language debe ser un grupo con default y, '
                         'opcionalmente, changes y code; por ejemplo:\nlanguage:\n  default: en')
    unknown = set(language) - {'default', 'changes', 'code'}
    if unknown or 'default' not in language:
        raise SetupError('.itaka/config.yaml: language solo admite default, obligatorio, '
                         'changes y code')
    for key, code in language.items():
        if not CODE.fullmatch(code):
            raise SetupError(f'.itaka/config.yaml: language.{key} no es un código de idioma: {code!r}')


def check_workspace(section):
    """Comprueba la sección workspace de un proyecto que pertenece a un workspace."""
    if section is None:
        return
    example = ('por ejemplo:\nworkspace:\n  id: recompensas-ws\n'
               '  repository: https://github.com/<organización>/recompensas-ws.git\n  migrated: false')
    if not isinstance(section, dict):
        raise SetupError('.itaka/config.yaml: workspace debe ser un grupo; ' + example)
    unknown = set(section) - {'id', 'repository', 'migrated', 'shared'}
    if unknown:
        raise SetupError('.itaka/config.yaml: workspace solo admite id, repository, migrated y shared; '
                         'claves desconocidas: ' + ', '.join(sorted(unknown)))
    for key in ('id', 'repository', 'migrated'):
        if not isinstance(section.get(key), str) or not section.get(key):
            raise SetupError(f'.itaka/config.yaml: falta workspace.{key}; ' + example)
    if section['migrated'] not in ('true', 'false'):
        raise SetupError('.itaka/config.yaml: workspace.migrated debe ser true o false, '
                         f'no {section["migrated"]!r}')
    shared = section.get('shared', [])
    if not isinstance(shared, list) or not all(shared):
        raise SetupError('.itaka/config.yaml: workspace.shared debe ser una lista de rutas; '
                         'por ejemplo:\n  shared:\n    - app/routes/**')


def render_workspace(section):
    """Sección workspace, con el mismo contenido que tenía el proyecto."""
    if not section:
        return ''
    lines = ['workspace:'] + [f'  {key}: {section[key]}' for key in ('id', 'repository', 'migrated')]
    if 'shared' in section:
        lines += ['  shared:'] + [f'    - {item}' for item in section['shared']]
    return '\n'.join(lines) + '\n'


def render(default, changes, code, own, workspace=None):
    text = asset('config-template.yaml')
    text = text.replace('default: <idioma>', f'default: {default}')
    text = text.replace('changes: <idioma>', f'changes: {changes}')
    text = text.replace('code: <idioma>', f'code: {code}')
    return text + ('knowledge:\n  layout: own\n' if own else '') + render_workspace(workspace)


def asset(name):
    return (ASSETS/name).read_text(encoding='utf-8')


def find_block(text):
    """Bloque del AGENTS.md raíz, entre sus marcas, o None si no está completo."""
    found = re.search(rf'^{BEGIN}\n.*?^<!-- END:itaka:root -->$', text, re.S | re.M)
    return found.group(0) if found else None


def root_block():
    return find_block(asset('root-agents-template.md'))


def appended(text, addition):
    return text.rstrip('\n') + '\n\n' + addition + '\n'


def read(path):
    return path.read_text(encoding='utf-8') if path.is_file() else None


def next_step(root):
    """okf-create si falta la base documental; ninguno si ya está completa."""
    return 'ninguno' if all((root/'docs'/name).is_file() for name in BASE) else 'okf-create'


def own_documents(root):
    """Documentos de docs/knowledge/ que no forman parte de la estructura de Itaka."""
    knowledge = root/'docs/knowledge'
    if not knowledge.is_dir():
        return []
    return sorted(item.name + ('/' if item.is_dir() else '')
                  for item in knowledge.iterdir() if item.name not in KNOWLEDGE)


def plan(root, language, changes_language, code_language, own=False):
    """Devuelve (cambios, traducir, siguiente) sin escribir. Cada cambio es (acción, ruta, contenido)."""
    changes, translate = [], []
    config = target(root, '.itaka/config.yaml')
    current = read(config)
    data = {}
    if current is not None:
        data = parse(current)
        validate(data)
    existing = data.get('language') or {}
    default = language or existing.get('default')
    if not default:
        raise SetupError('falta --language: el proyecto no tiene idioma configurado')
    code = code_language or existing.get('code')
    if not code:
        raise SetupError('falta --code-language: el proyecto no tiene configurado el idioma de los '
                         'nombres en el código')
    changes_code = changes_language or existing.get('changes') or default
    if not all(CODE.fullmatch(item) for item in (default, changes_code, code)):
        raise SetupError('los idiomas se indican con un código como es, en o pt-BR')
    own = own or (data.get('knowledge') or {}).get('layout') == 'own'
    wanted = render(default, changes_code, code, own, data.get('workspace'))
    if current is None:
        changes.append(('crear', config, wanted))
    elif parse(wanted) != data:
        changes.append(('completar', config, wanted))

    rules = target(root, 'docs/rules.md')
    if not rules.is_file():
        changes.append(('crear', rules, asset('project-rules.md')))
        translate.append('docs/rules.md')

    # Es de Itaka: va igual al del plugin y no se traduce.
    itaka = target(root, '.itaka/rules.md')
    text, wanted = read(itaka), asset('itaka-rules.md')
    if text != wanted:
        changes.append(('crear' if text is None else 'actualizar', itaka, wanted))

    main = target(root, 'AGENTS.md')
    text = read(main)
    if text is None:
        changes.append(('crear', main, '# Agents\n\n' + root_block() + '\n'))
        translate.append('AGENTS.md')
    elif BEGIN not in text.splitlines():
        changes.append(('agregar los enlaces a las reglas en', main, appended(text, root_block())))
        translate.append('AGENTS.md')
    elif default == 'es':
        # En otro idioma el bloque está traducido y no se puede comparar con la plantilla.
        block = find_block(text)
        if block and block != root_block():
            changes.append(('actualizar los enlaces a las reglas en', main, text.replace(block, root_block())))

    claude = root/'CLAUDE.md'
    if claude.is_symlink():
        pass
    else:
        claude = target(root, 'CLAUDE.md')
        text = read(claude)
        if text is None:
            changes.append(('crear', claude, '@AGENTS.md\n'))
        elif '@AGENTS.md' not in text.splitlines():
            changes.append(('agregar @AGENTS.md en', claude, appended(text, '@AGENTS.md')))

    if default == 'es':
        translate = []
    return changes, translate, next_step(root)


def write(path, content):
    """Escribe sin dejar archivos a medias."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + '.tmp')
    temporary.write_text(content, encoding='utf-8', newline='\n')
    temporary.replace(path)


def setup(root, language=None, changes_language=None, code_language=None, check=False, own=False):
    root = Path(root).resolve()
    if not root.is_dir():
        raise SetupError(f'no existe el proyecto: {root}')
    try:
        repository.check(root, configured=False)
    except repository.RepositoryError as error:
        raise SetupError(str(error)) from None
    changes, translate, step = plan(root, language, changes_language, code_language, own)
    if not check:
        for _, path, content in changes:
            write(path, content)
    return ([f'{action} {path.relative_to(root).as_posix()}' for action, path, _ in changes],
            translate, step)


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--language', help='idioma del proyecto, como es o en')
    parser.add_argument('--changes-language', help='idioma de docs/changes/, si es distinto')
    parser.add_argument('--code-language', help='idioma de los nombres en el código, como en')
    parser.add_argument('--own-knowledge', action='store_true',
                        help='conserva la organización propia de docs/knowledge/ (knowledge.layout: own)')
    parser.add_argument('--check', action='store_true', help='solo informa; no escribe')
    args = parser.parse_args()
    try:
        changes, translate, step = setup(args.root, args.language, args.changes_language,
                                         args.code_language, args.check, args.own_knowledge)
        root = args.root.resolve()
        own = own_documents(root)
        configured = 'layout: own' in (read(root/'.itaka/config.yaml') or '')
    except (SetupError, OSError, UnicodeDecodeError) as error:
        print(error, file=sys.stderr)
        return 1
    for line in changes:
        print(('pendiente: ' if args.check else '') + line)
    if not changes:
        print('Itaka ya está configurado.')
    for path in translate:
        print(f'traducir: {path}')
    if own and not configured and not args.own_knowledge:
        print('propuesta: docs/knowledge/ tiene documentación propia: ' + ', '.join(own))
    print(f'siguiente: {step}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
