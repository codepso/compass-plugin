---
name: okf-organize
description: >-
  Codepso Compass: Pasar a docs/triage/ la documentación de un proyecto que aún no sigue Compass, o adoptar la que ya coincide con su estructura, y actualizar las referencias desde código, instrucciones y documentos. También reúne las reglas para crear o revisar un documento.
  Usar cuando se pida organizar la documentación existente, o al crear o revisar documentos. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No clasifica los documentos de docs/triage/: quedan pendientes para organizarlos uno por uno.
  No usar para editar documentos en general, para el README (eso lo hace okf-readme) ni por «activar OKF».
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Organizar la documentación existente

## Antes de empezar

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Identifica el proyecto objetivo; si es ambiguo, pregunta. Lee sus instrucciones y `docs/rules.md` si existe. Pedir que se organice la documentación autoriza a proponer este movimiento, según el [Alcance de Compass](../../knowledge/framework/rules.md#alcance-de-compass).

## Pasos

1. Compara los dos modos con el comando siguiente, que no escribe nada. Si Python 3.10 o posterior no está disponible, informa y detente.

   ```sh
   python3 <carpeta de esta skill>/scripts/move_to_triage.py --root <proyecto> --check
   ```

   - **Modo `all`:** mueve a `docs/triage/` todo lo que hay en `docs/`, salvo `rules.md`.
   - **Modo `adopt`:** deja en su lugar lo que ya se llama como la estructura de Compass (`index.md`, `automation/`, `changes/`, `knowledge/`, `research/`, `resources/`) y mueve lo demás. Lo adoptado pasa a ser parte de Compass: por ejemplo, `docs/knowledge/` se considera conocimiento vigente.

   Si `docs/` ya tiene la estructura de Compass, los dos modos dan el mismo resultado. Un `docs/index.md` que se mueve pasa a `docs/triage/legacy-index.md`. Los archivos de historial, como `CHANGELOG.md`, no se cambian: el script solo informa sus referencias.
2. Si no hay nada que mover, informa y termina.
3. Presenta una sola propuesta. Por cada modo, en este orden:
   1. **Referencias desde código y desde instrucciones** (`AGENTS.md`, skills y agentes), con el archivo y la línea, la ruta actual y la nueva. Aclara que esos archivos cambiarán y que el cambio solo reemplaza la ruta.
   2. **Cuántas referencias desde documentos** se actualizarán, y las del historial, que no se cambian.
   3. **Qué pasará a `docs/triage/`** y, en el modo `adopt`, qué se adopta.
   4. Los avisos del script, y que las referencias externas, como wikis o marcadores, no se pueden detectar.

   Termina con: «¿Qué modo aplico: `all`, mover todo a `docs/triage/`, o `adopt`, adoptar lo que coincide con Compass y mover lo demás?» Si el script indica que los dos modos dan el mismo resultado, presenta uno solo y termina con: «Estos <N> documentos pasarán a `docs/triage/` y se actualizarán estas referencias. ¿Continúo?»
4. Con la respuesta, ejecuta el mismo comando sin `--check` y con `--mode all` o `--mode adopt`.

## Crear o revisar un documento

Aplica los [títulos e índices](../../knowledge/okf/rules.md#títulos-e-índices), el [conocimiento vigente](../../knowledge/okf/rules.md#conocimiento-vigente), si el documento va en `knowledge/`, y las [instrucciones compartidas](../../knowledge/okf/rules.md#instrucciones-compartidas) de OKF, y ubica el documento según [Base](../../knowledge/okf/directory-structure/base.md#ubicación-de-documentos).

## Al terminar

Informa lo que se movió, las referencias actualizadas y los avisos. La salida del script es la única fuente de lo que cambió. Si falta la [base documental](../../knowledge/okf/rules.md#base-documental), continúa con la skill `okf-create` de Codepso Compass sin preguntar antes; ella muestra qué creará y pide la aprobación. Si `okf-create` te llamó, vuelve a ella en lugar de llamarla de nuevo. Los documentos de `docs/triage/` quedan pendientes de organizar uno por uno.

## Recursos

- [Move to triage](scripts/move_to_triage.py) — busca las referencias y mueve los documentos; ejecútalo en los pasos 1 y 4.
