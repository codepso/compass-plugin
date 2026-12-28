"""Decide si Compass puede trabajar en una carpeta y en qué caso está su repositorio.

Uso: python3 repository.py --root <carpeta> [--projects <clave>,<clave>]

Comprueba en orden, y se detiene en el primer problema: git instalado, la raíz del repositorio,
.codepso/config.yaml en esa raíz y válido, GitHub CLI con sesión y el remoto. Responde el
proyecto y el caso (Git: sin remoto o Git: GitHub), Compass: sin configurar, o el error. Con
GitHub, informa también los commits de la rama actual que no están en el remoto, sin conectarse.
Con --projects, en un workspace, comprueba también esos proyectos y lista los que fallan.
Solo lee.
"""
import argparse
import importlib.util
from pathlib import Path
import re
import subprocess
import sys

SKILLS = Path(__file__).resolve().parents[2]
CONFIG = '.codepso/config.yaml'
NO_REMOTE, GITHUB = 'sin remoto', 'GitHub'
GUIDE = ('la guía Requirements de Codepso Compass: '
         'https://github.com/codepso/compass-plugin/blob/main/docs/resources/guides/installation/requirements.md')
REQUIREMENTS = f'Consulta cómo instalarlo en {GUIDE}'
GITHUB_URL = re.compile(r'^(https://([^@/]+@)?github\.com/|git@github\.com:|ssh://git@github\.com(:\d+)?/)')
NO_GIT = f'Codepso Compass necesita git, y no está instalado. {REQUIREMENTS}'
NO_GH = f'Codepso Compass necesita GitHub CLI (gh), y no está instalado. {REQUIREMENTS}'
NO_SESSION = ('GitHub CLI (gh) no tiene una sesión iniciada. Iníciala con `gh auth login`. '
              f'Consulta {GUIDE}')
NOT_REPOSITORY = 'Este proyecto no es un repositorio de git. Ejecuta `git init` en su carpeta.'
NOT_ROOT = 'La carpeta del proyecto debe ser la raíz de su repositorio: {}'
ONLY_GITHUB = 'Por ahora, Compass solo admite repositorios en GitHub.'


class RepositoryError(Exception):
    pass


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(*command):
    """(código, salida) del comando, o None si el programa no está instalado."""
    try:
        result = subprocess.run(command, capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return None
    return result.returncode, result.stdout.strip()


def validate(root):
    # Se carga aquí porque setup.py también usa este script.
    setup = load('codepso_setup_config', SKILLS/'setup/scripts/setup.py')
    try:
        setup.validate(setup.parse((root/CONFIG).read_text(encoding='utf-8')))
    except setup.SetupError as error:
        raise RepositoryError(str(error)) from None


def remote(root):
    """El caso del remoto, según origin."""
    names = run('git', '-C', str(root), 'remote')[1].split()
    if not names:
        return NO_REMOTE
    if 'origin' not in names:
        raise RepositoryError(ONLY_GITHUB)
    url = run('git', '-C', str(root), 'remote', 'get-url', 'origin')[1]
    if not GITHUB_URL.match(url):
        raise RepositoryError(ONLY_GITHUB)
    return GITHUB


def check(start, configured=True):
    """(raíz del proyecto, caso), o (None, None) si Compass no está configurado.

    Con configured=False, para setup, la configuración puede no existir todavía, y la carpeta
    debe ser la raíz de su repositorio.
    """
    start = Path(start).resolve()
    if run('git', '--version') is None:
        raise RepositoryError(NO_GIT)
    found = run('git', '-C', str(start), 'rev-parse', '--show-toplevel')
    if found[0] != 0:
        if (start/CONFIG).is_file() or not configured:
            raise RepositoryError(NOT_REPOSITORY)
        return None, None
    root = Path(found[1]).resolve()
    if not configured and root != start:
        raise RepositoryError(NOT_ROOT.format(root))
    if (root/CONFIG).is_file():
        validate(root)
    elif configured:
        return None, None
    if run('gh', '--version') is None:
        raise RepositoryError(NO_GH)
    if run('gh', 'auth', 'token')[0] != 0:
        raise RepositoryError(NO_SESSION)
    return root, remote(root)


def unpushed(root):
    """(rama, commits que no están en el remoto), o None si no hay nada que subir.

    No ejecuta git fetch: compara con las referencias de la última actualización.
    """
    def git(*args):
        return run('git', '-C', str(root), *args)
    branch = git('symbolic-ref', '--short', 'HEAD')
    if branch[0] != 0 or git('rev-parse', '--verify', '--quiet', 'HEAD')[0] != 0:
        return None
    branch = branch[1]
    if git('rev-parse', '--verify', '--quiet', '@{upstream}')[0] == 0:
        base = '@{upstream}'
    elif git('rev-parse', '--verify', '--quiet', f'refs/remotes/origin/{branch}')[0] == 0:
        base = f'refs/remotes/origin/{branch}'
    else:
        base = None
    count = int(git('rev-list', '--count', f'{base}..HEAD' if base else 'HEAD')[1] or 0)
    return (branch, count) if count else None


def projects(root, keys):
    """[(clave, problema)] de los proyectos del workspace que no cumplen las reglas."""
    migrate = load('codepso_migrate_projects', SKILLS/'workspace-migrate/scripts/migrate.py')
    try:
        paths = dict(migrate.workspace(root)[1])
    except migrate.MigrateError as error:
        raise RepositoryError(str(error)) from None
    unknown = [key for key in keys if key not in paths]
    if unknown:
        raise RepositoryError('claves que no están en .codepso/workspace.yml: ' + ', '.join(unknown))
    failed = []
    for key in keys:
        folder = (root/'projects'/paths[key]).resolve()
        if not folder.is_dir():
            failed.append((key, f'no está clonado en projects/{paths[key]}'))
            continue
        try:
            found, _ = check(folder)
        except RepositoryError as error:
            failed.append((key, str(error)))
            continue
        if found != folder:
            failed.append((key, 'no tiene su propio repositorio con Compass configurado'))
    return failed


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta de trabajo')
    parser.add_argument('--projects', help='claves de proyectos del workspace, separadas por comas')
    args = parser.parse_args()
    try:
        root, case = check(args.root)
        if root is None:
            print('Compass: sin configurar')
            return 0
        failed = projects(root, [key.strip() for key in args.projects.split(',') if key.strip()]) \
            if args.projects else []
    except (RepositoryError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    if failed:
        for key, problem in failed:
            print(f'Error: {key}: {problem}', file=sys.stderr)
        return 1
    print(f'Proyecto: {root}\nGit: {case}')
    pending = unpushed(root) if case == GITHUB else None
    if pending:
        print(f'Sin subir: {pending[1]} commit{"" if pending[1] == 1 else "s"} en {pending[0]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
