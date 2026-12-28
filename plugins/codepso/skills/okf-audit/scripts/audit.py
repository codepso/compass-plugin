"""Lista los archivos que cambiaron desde la última auditoría de la documentación y la cierra.

Uso: python3 audit.py --root <proyecto o workspace> files
     python3 audit.py --root <proyecto o workspace> save

files lista, por proyecto, los archivos cambiados desde su base, con y sin commit, sin contar
docs/ ni .codepso/audit.yml, y dice de dónde sale la base. En un workspace revisa los proyectos
migrados que están clonados. save guarda en .codepso/audit.yml el commit actual de cada
proyecto, para que la próxima auditoría empiece desde ahí; es el único que escribe ese archivo.
Lee workspace.yml con catalog.py y config.yaml con setup.py, a través de migrate.py.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]
AUDIT = '.codepso/audit.yml'
MIGRATED_PROJECT = ('Este proyecto está migrado al workspace `{}`: su documentación está ahí. '
                    'Audita desde la carpeta del workspace')
LINE = re.compile(r'^  ([A-Za-z0-9._-]+): ([0-9a-f]{7,40})$')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


migrate = load('codepso_migrate', SKILLS/'workspace-migrate/scripts/migrate.py')
AuditError = migrate.MigrateError


def git(folder, *args, check=True):
    try:
        result = subprocess.run(['git', '-C', str(folder), *args], capture_output=True, text=True, encoding='utf-8')
    except OSError:
        raise AuditError('no se encontró git') from None
    if check and result.returncode != 0:
        raise AuditError(f'{folder.name}: git {" ".join(args)}: {result.stderr.strip()}')
    return result.stdout.strip() if result.returncode == 0 else ''


def targets(root):
    """(es_workspace, [(clave, carpeta)], [avisos])."""
    if (root/migrate.catalog.WORKSPACE).is_file():
        _, projects = migrate.workspace(root)
        found, notices = [], []
        for key, path in projects:
            state = migrate.state(root, path)
            if state == migrate.MIGRATED:
                found.append((key, root/'projects'/path))
            elif state == migrate.NOT_CLONED:
                notices.append(f'{key}: no está clonado en projects/{path}; se omite')
        return True, found, notices
    section = (migrate.config(root) or {}).get('workspace') or {}
    if section.get('migrated') == 'true':
        raise AuditError(MIGRATED_PROJECT.format(section.get('id', '')))
    if not (root/'docs/knowledge').is_dir():
        raise AuditError('no existe docs/knowledge/: no hay documentación que auditar')
    return False, [(root.name, root)], []


def read_audit(root):
    path = root/AUDIT
    if not path.is_file():
        return {}
    saved = {}
    for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip() or line in ('schema_version: 1', 'projects:'):
            continue
        found = LINE.match(line)
        if not found:
            raise AuditError(f'{AUDIT}, línea {number}: formato no válido; lo escribe solo audit.py save')
        saved[found.group(1)] = found.group(2)
    return saved


def base(root, is_workspace, key, folder, saved):
    """(commit o None, origen)."""
    commit = saved.get(key)
    if commit and git(folder, 'rev-parse', '--verify', '--quiet', commit + '^{commit}', check=False):
        return commit, 'la última auditoría'
    if not is_workspace:
        commit = git(folder, 'log', '-1', '--format=%H', '--', 'docs/knowledge', check=False)
        if commit:
            return commit, 'el último cambio de docs/knowledge/'
        return None, 'no hay cambios de docs/knowledge/: se revisan todos los archivos'
    date = git(root, 'log', '-1', '--format=%cI', '--', 'docs/knowledge', check=False)
    commit = git(folder, 'rev-list', '-1', f'--before={date}', 'HEAD', check=False) if date else ''
    if commit:
        return commit, f'el último commit hasta el cambio de docs/knowledge/ del workspace ({date[:10]})'
    return None, 'no hay commits anteriores a la documentación del workspace: se revisan todos los archivos'


def counted(name):
    return not (name.startswith('docs/') or name == AUDIT)


def changed(folder, commit):
    if commit:
        files = set(git(folder, 'diff', '--name-only', commit).splitlines())
    else:
        files = set(git(folder, 'ls-files').splitlines())
    files |= set(git(folder, 'ls-files', '--others', '--exclude-standard').splitlines())
    return sorted(name for name in files if name and counted(name))


def files(root):
    """([(clave, commit, origen, [archivos])], avisos)."""
    root = Path(root).resolve()
    is_workspace, found, notices = targets(root)
    saved = read_audit(root)
    result = []
    for key, folder in found:
        commit, origin = base(root, is_workspace, key, folder, saved)
        result.append((key, commit, origin, changed(folder, commit)))
    return result, notices


def save(root):
    """Guarda el commit actual de cada proyecto revisado."""
    root = Path(root).resolve()
    _, found, _ = targets(root)
    saved = read_audit(root)
    for key, folder in found:
        saved[key] = git(folder, 'rev-parse', 'HEAD')
    text = 'schema_version: 1\nprojects:\n' + ''.join(f'  {key}: {commit}\n' for key, commit in saved.items())
    migrate.setup.write(root/AUDIT, text)
    return [f'{key}: {saved[key][:7]}' for key, _ in found]


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto o del workspace')
    parser.add_argument('command', choices=['files', 'save'])
    args = parser.parse_args()
    try:
        if args.command == 'files':
            result, notices = files(args.root)
            for key, commit, origin, names in result:
                print(f'{key}: base {commit[:7] if commit else "—"}, {origin}')
                print('\n'.join(f'  {name}' for name in names) or '  sin cambios')
            for line in notices:
                print('aviso: ' + line)
            print(f'Archivos por revisar: {sum(len(names) for *_, names in result)}')
        else:
            print('Guardado en .codepso/audit.yml:\n' + '\n'.join('  ' + line for line in save(args.root)))
    except (AuditError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
