# Sync change

Procedimiento para pasar al workspace el knowledge de un change `Pendiente de workspace` de un proyecto migrado.

## Pasos

1. Lee la carpeta del change en `projects/<path>/docs/changes/<change>/` y el `docs/knowledge/` del workspace.
2. Prepara la propuesta con los pasos 2 a 12 de [Close change](../../sdd-close/references/close-change.md), con el workspace como ámbito: lo que entregó el change va a las features del workspace, con la clave del proyecto en su línea `**Proyectos:**` y lo técnico en su grupo `**<clave>**` de `Implementación`. Si su `overview.md` tiene `**Type:** quick-change`, prepara el knowledge según [Close quick-change](../../sdd-close/references/close-quick-change.md#preparar-el-knowledge). Como el change se borra del proyecto, en el paso 11 la propuesta indica que lo hará `sync.py remove`.
3. Presenta la propuesta y espera la aprobación explícita.
4. Si el usuario no la aprueba, pregunta el motivo y anótalo en el change; sigue pendiente:

   ```sh
   python3 <carpeta de workspace-sync>/scripts/sync.py --root <workspace> defer <clave> <change> --reason "<motivo>"
   ```

   Haz el commit del proyecto: `docs(changes): defer <change>`.
5. Con la aprobación, escribe los cambios en el workspace, comprueba las features y regenera el catálogo; corrige lo que indiquen:

   ```sh
   python3 <carpeta de sdd-close>/scripts/check_knowledge.py --root <workspace>
   python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace>
   ```

6. Haz el commit del workspace: `docs(knowledge): close <change> of <clave>`.
7. Borra el change del proyecto y cierra su fila del [historial de changes](../../sdd-start/references/anatomy.md#historial-de-changes). El script no continúa si el workspace tiene cambios sin commit:

   ```sh
   python3 <carpeta de workspace-sync>/scripts/sync.py --root <workspace> remove <clave> <change>
   ```

8. Haz el commit del proyecto en su repositorio, según [Git en un workspace](../../../knowledge/framework/git.md#workspace): `docs(changes): close <change>`.
