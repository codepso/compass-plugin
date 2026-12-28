"""Comprueba el plan.md de un quick-change sin cambiar nada.

Uso: python3 check_plan.py --root <proyecto> --change <carpeta>
Comprueba lo que se puede contar: 5 tareas como máximo, sin datos pendientes ni textos de la
plantilla, una evidencia por regla, y que cada punto tenga una tarea y cada tarea nombre un punto
que existe. Que el change no afecte a otros y no sea delicado lo comprueba el agente en el código.
"""
import argparse
from pathlib import Path
import re
import sys

LIMIT = 5
RULES = ('No afecta a otros', 'Es pequeño', 'Está claro', 'No es delicado')
POINT = re.compile(r'^- \*\*(P\d+)\*\*\s+—\s+\S')
RULE = re.compile(r'^(\d)\. \*\*(.+?):\*\*\s*(Cumple|No cumple)\b[.,:;]?\s*(.*)$')
TASK = re.compile(r'^- \[[ x]\] (T-\d+)\s+—\s+\S')
CHECK = re.compile(r'^\s+- Comprobación:\s*\S')
PROJECTS = '**Proyectos:**'


class PlanError(Exception):
    pass


def sections(text):
    """Líneas de cada sección de segundo nivel, sin los bloques de código."""
    found, current, fence = {'': []}, '', False
    for line in text.splitlines():
        if line.lstrip().startswith('```'):
            fence = not fence
            continue
        if fence:
            continue
        if line.startswith('## '):
            current = line[3:].strip()
            found.setdefault(current, [])
        else:
            found[current].append(line)
    return found


def tasks(lines):
    """[(identificador, puntos que cumple, tiene comprobación, proyecto)]."""
    found, project = [], None
    for line in lines:
        match = TASK.match(line)
        if line.startswith('### '):
            project = line[4:].strip()
        elif match:
            group = re.search(r'\((P\d+(?:,\s*P\d+)*)\)\s*$', line)
            found.append([match.group(1), re.findall(r'P\d+', group.group(1)) if group else [], False, project])
        elif found and CHECK.match(line):
            found[-1][2] = True
    return found


def check(text):
    """Problemas del plan; [] si está completo."""
    errors = []
    parts = sections(text)
    body = '\n'.join(line for lines in parts.values() for line in lines)
    plain = re.sub(r'`[^`]*`', '', body)
    if re.search(r'\bPendiente\b', plain):
        errors.append('queda un dato `Pendiente`: un quick-change no puede tener decisiones pendientes')
    if re.search(r'<[^<>\n]+>', plain):
        errors.append('quedan textos de la plantilla entre `< >`')

    points = [match.group(1) for line in parts.get('Debe cumplir', []) if (match := POINT.match(line))]
    if not points:
        errors.append('falta al menos un punto en `Debe cumplir`')

    rules = {}
    for line in parts.get('Reglas', []):
        match = RULE.match(line)
        if match:
            rules[match.group(2)] = match.group(4).strip()
    for number, name in enumerate(RULES, 1):
        if name not in rules:
            errors.append(f'falta la regla {number}, {name}, con `Cumple` o `No cumple`')
        elif not rules[name]:
            errors.append(f'la regla {number}, {name}, no dice en qué se basa')

    items = tasks(parts.get('Tareas', []))
    if not items:
        errors.append('falta al menos una tarea')
    if len(items) > LIMIT:
        errors.append(f'hay {len(items)} tareas y el máximo es {LIMIT}: no cumple la regla 2, Es pequeño')
    names = [item[0] for item in items]
    for kind, values in (('el punto', points), ('la tarea', names)):
        for value in sorted({value for value in values if values.count(value) > 1}):
            errors.append(f'{kind} {value} está repetido')
    covered = set()
    for name, refs, checked, _ in items:
        if not refs:
            errors.append(f'{name} no dice qué punto cumple, como `(P1)`')
        if not checked:
            errors.append(f'{name} no tiene su `Comprobación`')
        errors += [f'{name} nombra {ref}, que no está en `Debe cumplir`' for ref in refs if ref not in points]
        covered.update(refs)
    errors += [f'{point} no tiene ninguna tarea' for point in points if point not in covered]

    listed = [line[len(PROJECTS):] for line in parts[''] if line.startswith(PROJECTS)]
    if listed:
        keys = [key.strip() for key in listed[0].split(',') if key.strip()]
        used = [item[3] for item in items]
        errors += [f'{item[0]} no está en la sección de un proyecto' for item in items if not item[3]]
        errors += [f'`{key}` no tiene tareas' for key in keys if key not in used]
        errors += [f'la sección `{key}` no está en la línea `Proyectos`'
                   for key in sorted({key for key in used if key and key not in keys})]
    return errors


def load(root, change):
    folder = Path(root).resolve()/'docs/changes'/change
    overview, plan = folder/'overview.md', folder/'plan.md'
    if not overview.is_file():
        raise PlanError(f'no existe docs/changes/{change}/overview.md')
    if '**Type:** quick-change' not in overview.read_text(encoding='utf-8').splitlines():
        raise PlanError(f'`{change}` no es un quick-change')
    if not plan.is_file():
        raise PlanError(f'no existe docs/changes/{change}/plan.md')
    return plan.read_text(encoding='utf-8')


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding='utf-8', errors='replace')
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--root', type=Path, default=Path.cwd(), help='carpeta del proyecto')
    parser.add_argument('--change', required=True, help='carpeta del change en docs/changes/')
    args = parser.parse_args()
    try:
        errors = check(load(args.root, args.change))
    except (PlanError, OSError, UnicodeDecodeError) as error:
        print(f'Error: {error}', file=sys.stderr)
        return 1
    for error in errors:
        print(error, file=sys.stderr)
    if not errors:
        print('El plan está completo.')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
