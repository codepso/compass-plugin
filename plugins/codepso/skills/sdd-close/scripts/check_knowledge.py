"""Comprueba el formato de las features de docs/knowledge/.

Uso: python3 check_knowledge.py --root <proyecto>
No escribe nada. Termina con código 1 si encuentra errores.
En un workspace, con .codepso/workspace.yml, cada feature necesita la línea **Proyectos:** y su
Implementación se agrupa por esos proyectos. Los proyectos desconocidos los detecta catalog.py.
"""
import argparse
from pathlib import Path
import re
import sys

# Secciones de una feature, en su orden. Ejemplos es opcional.
SECTIONS = ['Funcionalidades', 'Reglas', 'Ejemplos', 'Implementación']
REQUIRED = {'Funcionalidades', 'Reglas', 'Implementación'}


def sections(lines):
    """Títulos H2 con sus líneas, en orden."""
    found = []
    for line in lines:
        if line.startswith('## '):
            found.append((line[3:].strip(), []))
        elif found:
            found[-1][1].append(line)
    return found


def check_projects(name, lines, found):
    """Errores de la línea Proyectos y de la Implementación por proyecto de un workspace."""
    body = [line for line in lines[1:] if line.strip()]
    line = body[1] if len(body) > 1 else ''
    if not line.startswith('**Proyectos:**'):
        return [f'{name}: en un workspace, la línea «**Proyectos:** <clave>, …» va debajo de la descripción']
    projects = [item.strip() for item in line[len('**Proyectos:**'):].split(',') if item.strip()]
    if not projects:
        return [f'{name}: la línea Proyectos no nombra ningún proyecto']
    errors = []
    for title, content in found:
        if title != 'Implementación':
            continue
        groups = [text.strip()[2:-2] for text in content if re.fullmatch(r'\*\*[^*]+\*\*', text.strip())]
        if not groups:
            errors.append(f'{name}: en un workspace, Implementación se agrupa por proyecto, como «**{projects[0]}**»')
        for group in groups:
            if group not in projects:
                errors.append(f'{name}: Implementación tiene el grupo «{group}», que no está en Proyectos')
    return errors


def check_feature(path, workspace=False):
    """Errores de una feature."""
    name = path.name
    lines = path.read_text(encoding='utf-8').splitlines()
    errors = []
    if not lines or not lines[0].startswith('# '):
        errors.append(f'{name}: la primera línea debe ser el título «# <Feature>»')
    body = [line for line in lines[1:] if line.strip()]
    if not body or body[0].startswith('#'):
        errors.append(f'{name}: falta la línea de descripción debajo del título')
    found = sections(lines)
    titles = [title for title, _ in found]
    unknown = [title for title in titles if title not in SECTIONS]
    if unknown:
        errors.append(f'{name}: secciones no permitidas: {", ".join(unknown)}')
    known = [title for title in titles if title in SECTIONS]
    if known != sorted(known, key=SECTIONS.index) or len(known) != len(set(known)):
        errors.append(f'{name}: el orden debe ser {", ".join(SECTIONS)}')
    missing = sorted(REQUIRED - set(titles), key=SECTIONS.index)
    if missing:
        errors.append(f'{name}: faltan las secciones {", ".join(missing)}')
    for title, content in found:
        if title != 'Reglas':
            continue
        if any(line.strip() and not line.startswith('- ') for line in content):
            errors.append(f'{name}: Reglas debe ser una sola lista, sin grupos ni subniveles')
    if workspace:
        errors += check_projects(name, lines, found)
    return errors


def check(root):
    """Devuelve (número de features, errores)."""
    root = Path(root).resolve()
    knowledge = root/'docs/knowledge'
    workspace = (root/'.codepso/workspace.yml').is_file()
    folder = knowledge/'features'
    if not folder.is_dir():
        return 0, ['no existe docs/knowledge/features/']
    features = sorted(folder.glob('*.md'))
    index = knowledge/'index.md'
    text = index.read_text(encoding='utf-8') if index.is_file() else ''
    linked = set(re.findall(r'\]\(features/([^)#]+\.md)', text))
    errors = []
    for path in features:
        errors += check_feature(path, workspace)
        if path.name not in linked:
            errors.append(f'{path.name}: docs/knowledge/index.md no la enlaza')
    return len(features), errors


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    args = parser.parse_args()
    count, errors = check(args.root)
    for line in errors:
        print('error: ' + line)
    if errors:
        return 1
    print(f'Features correctas: {count}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
