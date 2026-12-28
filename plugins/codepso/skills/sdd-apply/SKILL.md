---
name: sdd-apply
description: >-
  Codepso Compass: Programar una release con tareas aprobadas, o un quick-change con su plan aprobado, y verificar el resultado: cambiar el código, la configuración o la infraestructura y comprobar cada criterio con evidencia.
  Usar cuando se pida implementar o verificar una release o un quick-change. Solo en un proyecto con .codepso/config.yaml o si se invoca la skill o se nombra Compass.
  No define requisitos ni tareas (sdd-propose) ni cierra la release o el change (sdd-close).
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Apply

Tercera phase de SDD: programar lo aprobado y comprobar que cumple. Se repite en cada release.

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`. Si no puedes abrir un archivo, revisa esa ruta.

Lee y cumple [Project configuration](../../knowledge/sdd/rules.md#configuración-del-proyecto) para el proyecto objetivo.

## Stages

| Stage | Change completo | Quick-change | Cuándo se detiene |
| --- | --- | --- | --- |
| Implement | [Implement](references/implement.md) | [Implement quick-change](references/implement-quick-change.md) | Se elige la rama y, si es nueva, se aprueba el pull request |
| Verify | [Verify](references/verify.md) | [Verify quick-change](references/verify-quick-change.md) | No se detiene: se muestra el resultado |

## Pasos

1. Aplica [Stage que toca](../../knowledge/sdd/rules.md#stage-que-toca) y sigue el archivo de ese stage, según el tipo de change.
2. Al terminar Implement, continúa con Verify. Si hay un pull request sin fusionar, detente: Verify se hace al usar otra vez esta skill.

## Al terminar

Informa lo que cambió y el resultado de cada criterio. Si todos se cumplen, sigue Close, con [`sdd-close`](../sdd-close/SKILL.md).
