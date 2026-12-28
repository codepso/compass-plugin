---
name: workspace-migrate
description: >-
  Codepso Compass: Migrar al workspace el knowledge de un proyecto que ya usa Compass: fusionar sus documentos con los del workspace, proponer su lista shared, dejar en el proyecto solo el enlace al workspace y marcarlo con migrated: true.
  Usar cuando se pida migrar un proyecto a su workspace. Solo en un workspace, con .codepso/workspace.yml, o si se invoca la skill o se nombra Compass.
  No crea el workspace ni clona proyectos: eso lo hace Codepso CLI.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Migrar un proyecto al workspace

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`.

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Entradas: la carpeta del workspace y la clave del proyecto en `.codepso/workspace.yml`, si el usuario la indicó.
Lee: [Workspace](../../knowledge/okf/directory-structure/workspace.md#migrar-un-proyecto).

## Pasos

1. Muestra el estado de cada proyecto con el comando siguiente. Si termina con un error, como al usarlo fuera de un workspace, muestra su mensaje y detente.

   ```sh
   python3 <carpeta de esta skill>/scripts/migrate.py --root <workspace> status
   ```

2. Si el usuario no indicó el proyecto, pregunta cuál de los que se pueden migrar quiere migrar. Después comprueba que se pueda migrar; si falla, muestra el mensaje y detente:

   ```sh
   python3 <carpeta de esta skill>/scripts/migrate.py --root <workspace> check <clave>
   ```

3. Sigue [Migrate project](references/migrate-project.md) para proponer la migración, escribirla en el workspace y hacer su commit.
4. Termina la migración en el proyecto con la lista `shared` aprobada. Si falla, el proyecto no cambia: muestra el mensaje, corrige la causa en el workspace y repite este paso.

   ```sh
   python3 <carpeta de esta skill>/scripts/migrate.py --root <workspace> finish <clave> --shared <patrón> <patrón>
   ```

5. Haz el commit del proyecto en su repositorio, según [Git en un workspace](../../knowledge/framework/git.md#workspace): `git -C projects/<path> commit`, con la descripción `docs(knowledge): move knowledge to <id del workspace>`.

## Reglas

- La migración es irreversible: ninguna skill devuelve el knowledge al proyecto ni vuelve a poner `migrated: false`.
- No borres ni escribas nada en el proyecto fuera del paso 4.

## Al terminar

Entrega: el knowledge del proyecto fusionado en el workspace, con su commit, y el proyecto con solo el enlace en `docs/knowledge/index.md` y `migrated: true`, con su commit.
Comprueba: que `migrate.py status` muestre el proyecto como `Migrado` y que el catálogo muestre sus features.
Informa: qué documentos se fusionaron y dónde, la lista `shared` y los dos commits.

Por ejemplo, al migrar `backend` de `recompensas-ws`, su `features/puntos.md` pasa a `docs/knowledge/features/puntos.md` del workspace, con `**Proyectos:** backend`, y `projects/backend/docs/knowledge/` queda solo con su `index.md`.

## Recursos

- [migrate.py](scripts/migrate.py) — muestra el estado de los proyectos, comprueba que uno se pueda migrar y termina la migración en el proyecto.
- [Migrate project](references/migrate-project.md) — léelo para proponer y escribir la migración en el workspace.
