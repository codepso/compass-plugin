---
name: sdd-close
description: >-
  Codepso Compass: Cerrar una release verificada, un change con todas sus releases cerradas o un quick-change verificado: pasar al change la deuda, los resúmenes y las líneas del changelog de la release y eliminar su carpeta, o documentar el change en el knowledge/ de su ámbito y eliminar su planificación.
  Usar cuando se pide cerrar una release, un change o un quick-change. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No verifica: eso lo hace sdd-apply.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Close

Última phase de SDD: guardar lo que sigue siendo útil y eliminar la planificación. Se hace en cada release y, después de la última, en el change.

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`. Si no puedes abrir un archivo, revisa esa ruta.

Lee y cumple [Project configuration](../../knowledge/sdd/rules.md#configuración-del-proyecto) para el proyecto objetivo.

Entradas: la tabla de releases del `overview.md` del change y sus documentos. Para cerrar el change, también el `docs/knowledge/` del mismo ámbito que el change.

## Stages

| Stage | Instrucciones | Cuándo se detiene |
| --- | --- | --- |
| Close release | [Close release](references/close-release.md) | Se aprueba el cierre |
| Close change | [Close change](references/close-change.md) | Se aprueba el cierre |
| Close change, en un [quick-change](../../knowledge/sdd/rules.md#stages-del-quick-change) | [Close quick-change](references/close-quick-change.md) | Se aprueba el cierre |

## Pasos

1. Aplica [Stage que toca](../../knowledge/sdd/rules.md#stage-que-toca) y sigue el archivo de ese stage. No preguntes antes qué se cierra: la propuesta de cierre lo dice.
2. Si la release cerrada era la última, continúa con Close change. Si quedan releases, informa que sigue Propose, con [`sdd-propose`](../sdd-propose/SKILL.md), en la siguiente.

## Al terminar

Entrega: la release cerrada en el `overview.md`, con su deuda, sus resúmenes y sus líneas del changelog en el change y su carpeta eliminada, o el change documentado en `docs/knowledge/`, sus líneas en el `CHANGELOG.md` de la raíz y su carpeta eliminada.
Comprueba: el resultado indicado en el procedimiento seguido.
Informa: qué se cerró, los cambios aplicados y lo que sigue pendiente.

Por ejemplo, al cerrar la release `01` de `pagos-en-linea`, su fila del `overview.md` muestra `Close release` en `Stage` y `Terminado` en los dos estados. Cuando todas sus releases están cerradas, el change puede cerrarse.

## Recursos

- [Close release](references/close-release.md) — léelo para cerrar una release.
- [Close change](references/close-change.md) — léelo para cerrar el change.
- [Close quick-change](references/close-quick-change.md) — léelo para cerrar un quick-change.
- [Release summary template](assets/release-summary-template.md) — formato del resumen de una release en el `specification.md` y el `design.md` del change.
- [Check knowledge](scripts/check_knowledge.py) — comprueba el formato de las features; ejecútalo al terminar de cerrar un change.
- [Changelog](scripts/changelog.py) — dice en qué sección del `CHANGELOG.md` de la raíz se escribe; ejecútalo al preparar el cierre de un change.

Las plantillas de `docs/knowledge/` y del changelog están en [Templates](../../knowledge/okf/templates/index.md).
