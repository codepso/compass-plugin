---
name: workspace-sync
description: >-
  Codepso Compass: Poner al día un workspace: regenerar su catálogo y pasar a su knowledge, con aprobación, lo que dejaron pendiente los changes autorizados en sus proyectos migrados.
  Usar cuando se pida sincronizar o poner al día el workspace. Solo en un workspace, con .codepso/workspace.yml, o si se invoca la skill o se nombra Compass.
  No migra proyectos: eso lo hace workspace-migrate.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Poner al día el workspace

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`.

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Entradas: la carpeta del workspace.
Lee: [Workspace](../../knowledge/okf/directory-structure/workspace.md#trabajar-en-un-proyecto-migrado).

## Pasos

1. Muestra los changes pendientes con el comando siguiente, que también regenera `docs/catalog.md`. Si termina con un error, como al usarlo fuera de un workspace, muestra su mensaje y detente.

   ```sh
   python3 <carpeta de esta skill>/scripts/sync.py --root <workspace> status
   ```

2. Si el catálogo cambió, haz su commit en el workspace: `docs(catalog): update the catalog`.
3. Si no hay changes `Pendiente de workspace`, informa y termina. Si los hay, sigue [Sync change](references/sync-change.md) con cada uno, en el orden de la lista.

## Reglas

- No pases nada al workspace sin la aprobación del usuario.
- Haz siempre el commit del workspace antes de borrar el change del proyecto.

## Al terminar

Entrega: el catálogo al día y, por cada change aprobado, su knowledge en el workspace y su carpeta borrada del proyecto, cada uno con su commit. Los no aprobados siguen pendientes, con su motivo.
Comprueba: que `sync.py status` ya no muestre los changes que se pasaron.
Informa: qué changes se pasaron, qué documentos del workspace cambiaron, cuáles siguen pendientes y por qué, y los commits.

Por ejemplo, `exportar-members` de backend pasa a la feature Members del workspace, con `backend` en su línea `Proyectos`, y `projects/backend/docs/changes/exportar-members/` deja de existir.

## Recursos

- [sync.py](scripts/sync.py) — lista los changes pendientes y regenera el catálogo, anota por qué un change sigue pendiente y borra del proyecto el change ya pasado.
- [Sync change](references/sync-change.md) — léelo para pasar un change pendiente al workspace.
