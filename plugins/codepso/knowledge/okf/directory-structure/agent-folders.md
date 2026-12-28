# Agent folders

Carpetas de agentes y skills propios de un proyecto de software. `.agents/` es la fuente única; las carpetas de cada cliente salen de ella.

## Estructura

```text
<project>/
├── .agents/                  # aquí se edita
│   ├── agents/<rol>.md
│   ├── skills/<nombre>/SKILL.md
│   └── scripts/sync_agents.py
├── .claude/                  # lo produce sync_agents.py
│   ├── agents/<rol>.md       # generado
│   └── skills/<nombre>       # enlace a .agents/skills/<nombre>
└── .codex/
    └── agents/<rol>.toml     # generado
```

Codex lee `.agents/skills/` directamente. Las carpetas vacías `.agents/agents/`, `.agents/skills/`, `.claude/agents/`, `.claude/skills/` y `.codex/agents/` se conservan con un `.gitkeep`.

El formato del agente fuente está en la ayuda de [sync_agents.py](../../../skills/okf-create/assets/sync_agents.py) (`--help`). La instrucción para el proyecto está en la sección `Agentes y skills` de las [reglas de Compass](../../../skills/setup/assets/compass-rules.md), que Setup copia en `.codepso/rules.md`.

## Sincronización

[sync_agents.py](../../../skills/okf-create/assets/sync_agents.py) se copia a `.agents/scripts/sync_agents.py` y se ejecuta con Python 3.10 o posterior, sin librerías adicionales.

- Genera o actualiza los agentes de Claude Code y Codex, y enlaza cada skill en `.claude/skills/`.
- Quita los archivos generados y los enlaces cuya fuente se eliminó.
- No modifica archivos ni enlaces que no haya creado: los avisa.
- Con `--check` informa lo pendiente sin escribir y termina con error si hay algo.
- Si el sistema no permite enlaces simbólicos, se detiene; no copia las skills.

Los agentes que ya existan solo en `.claude/` o `.codex/` no se importan: para sincronizarlos hay que pasarlos a `.agents/agents/`.

## Preparar las carpetas

1. Comprueba solo qué carpetas y archivos de la estructura existen, sin abrir los agentes ni las skills, y propón crear lo que falte, con la copia de `sync_agents.py`. Copia el script y compáralo sin leer su contenido; si `.agents/scripts/sync_agents.py` es distinto, propón actualizarlo sin sobrescribirlo antes de la aprobación.
2. No muevas ni cambies agentes o skills existentes, ni crees agentes, skills o configuración de los clientes.
3. No ejecutes `sync_agents.py` sin aprobación. Si ya hay agentes o skills en `.agents/`, ofrece ejecutarlo.
