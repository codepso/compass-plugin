---
name: okf-create
description: >-
  Codepso Compass: Crear la estructura de un proyecto según OKF: carpetas e índices de docs/ y las carpetas de agentes y skills.
  Usar cuando se pida crear o preparar la documentación del proyecto. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  Si docs/ ya tiene documentos, primero los pasa a docs/triage/ con okf-organize.
  No usar por «activar OKF» ni por una mención aislada del producto.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Crear la documentación de un proyecto

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`. Si no puedes abrir un archivo, revisa esa ruta.

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Identifica el proyecto objetivo; si es ambiguo, pregunta. Lee las instrucciones aplicables del proyecto y `docs/rules.md` si existe.

Lee y modifica solo archivos del proyecto objetivo y del plugin. No busques ejemplos en otras carpetas o proyectos.

Lee las [reglas compartidas de OKF](../../knowledge/okf/rules.md) para la aprobación de cambios, los títulos, los índices y los enlaces. Cumple también [Documentación existente](../../knowledge/okf/rules.md#documentación-existente).

## Pasos

1. Si `docs/` contiene algo más que `rules.md` y todavía no existe `docs/triage/`, sigue [OKF organize](../okf-organize/SKILL.md). Si `docs/triage/` existe, esa organización ya se hizo: no la repitas. Si después falta algo de la [Base documental](../../knowledge/okf/rules.md#base-documental), propón crearlo con las plantillas.
2. En un proyecto de software, comprueba qué falta con el comando siguiente, que no escribe nada. No leas ni redactes los archivos antes de que los cree. En otro ámbito no lo ejecutes: propón la estructura según [Base](../../knowledge/okf/directory-structure/base.md).

   ```sh
   python3 <carpeta de esta skill>/scripts/create_structure.py --root <proyecto> --name "<nombre del proyecto>" --check
   ```

   Si el proyecto tiene `.codepso/workspace.yml`, es un [workspace](../../knowledge/okf/directory-structure/workspace.md): el script también crea `docs/catalog.md` con [catalog.py](scripts/catalog.py) y lo enlaza desde `docs/index.md`. Si `workspace.yml` tiene errores, el script no escribe nada; explícalos y detente. Sin `workspace.yml`, no se crea el catálogo.

   En un proyecto migrado a un workspace, con `migrated: true` en la sección `workspace` de su `.codepso/config.yaml`, `docs/knowledge/` solo tiene `index.md`, con el enlace al workspace de la [plantilla](../../knowledge/okf/templates/migrated-index-template.md).

   Como nombre usa el de la carpeta, con espacios y mayúscula inicial, salvo que el usuario o las instrucciones del proyecto indiquen otro; no lo busques en otros archivos.

   Si Python 3.10 o posterior no está disponible, informa y detente.
3. Presenta una sola propuesta corta, en lenguaje simple y sin mencionar los pasos de la skill: qué carpetas y archivos se crearán, cuáles se modificarán, los avisos del script y la pregunta de aprobación.
4. Con la aprobación, ejecuta el mismo comando sin `--check`. Agrega `--update-sync` solo si se aprobó reemplazar un `sync_agents.py` distinto. Si el [idioma](../../knowledge/framework/language.md#idioma-del-proyecto) de lo que el script acaba de escribir no es `es`, tradúcelo; `docs/changes/index.md` y `docs/changes/overview.md` usan el idioma de los changes; `sync_agents.py` no se traduce. No modifiques el `AGENTS.md` raíz.
5. No crees agentes ni skills. Si ya hay alguno en `.agents/`, ofrece ejecutar `python3 .agents/scripts/sync_agents.py`, y hazlo solo con aprobación.

## Al terminar

Informa los archivos creados o modificados, sus avisos y las decisiones pendientes, distinguiendo propuestas de cambios aplicados. La salida del script es la única fuente de lo que se creó: no ejecutes comprobaciones adicionales ni atribuyas otros archivos a esta ejecución. Comprueba nombres, títulos, índices y enlaces solo de los documentos que hayas escrito sin el script.

## Recursos

- [Create structure](scripts/create_structure.py) — crea las carpetas y los archivos que faltan; ejecútalo en los pasos 2 y 4.
- [Catalog](scripts/catalog.py) — genera `docs/catalog.md` de un workspace; lo ejecuta Create structure. Otras skills lo ejecutan por su ruta.
- [Índices](assets/docs/index.md) — carpeta `assets/docs/` que copia el script; úsala en el paso 1.
- [Sync agents](assets/sync_agents.py) — script que `create_structure.py` copia a `.agents/scripts/sync_agents.py`.
