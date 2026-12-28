---
name: okf-audit
description: >-
  Codepso Compass: Auditar la documentación: comparar docs/knowledge/ con el código que cambió desde la última auditoría, mostrar cada diferencia y, con aprobación, corregir la documentación o registrar la deuda.
  Usar cuando se pida auditar la documentación o comprobar si sigue coincidiendo con el código. Funciona en un proyecto con .codepso/config.yaml o en un workspace, o si se invoca la skill o se nombra Compass.
  No cambia el código: lo que haya que corregir en él queda en docs/knowledge/debt.md para un change.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Auditar la documentación

## Antes de empezar

Los enlaces de esta skill parten de la carpeta de este archivo: `../../knowledge/` es la carpeta `knowledge/` que está dentro del plugin, junto a `skills/`.

Antes de cualquier otro paso, lee y cumple [Activation](../../knowledge/framework/activation.md).

Entradas: la carpeta del proyecto o del workspace.
Lee: [Audit](../../knowledge/okf/audit.md) y, si el proyecto tiene `knowledge.layout: own`, [Organización propia](../../knowledge/okf/directory-structure/base.md#organización-propia).

## Pasos

1. Lista los archivos por revisar. Si termina con un error, como en un proyecto migrado, muestra su mensaje y detente:

   ```sh
   python3 <carpeta de esta skill>/scripts/audit.py --root <carpeta> files
   ```

2. Si no hay archivos por revisar, informa que la documentación está al día y sigue en el paso 6.
3. Lee solo los archivos listados y compáralos con las features del `docs/knowledge/` que los describen: funcionalidades, reglas e implementación. Con `knowledge.layout: own`, compáralos con los documentos propios del proyecto.
4. Muestra cada diferencia con el dato de cada lado y el archivo, por ejemplo: «La regla dice 1000 puntos y el código usa 1200 (`app/services/redeem.py`)». No des ningún lado por correcto.
5. Pregunta, una por una, qué lado es el correcto y espera cada respuesta:
   - **El código:** actualiza la feature con el valor del código.
   - **La documentación:** agrega una línea bajo la feature en `docs/knowledge/debt.md`, con la [plantilla de deuda](../../knowledge/okf/templates/debt-template.md), para corregir el código en un change.
   - Sin respuesta, no escribas nada sobre esa diferencia.
6. Si cambiaste features, compruébalas con `python3 <carpeta de sdd-close>/scripts/check_knowledge.py --root <carpeta>`. En un workspace, regenera también el catálogo con `python3 <carpeta de okf-create>/scripts/catalog.py --root <carpeta>`.
7. Cierra la auditoría, para que la próxima empiece desde aquí. Si se interrumpe antes, no ejecutes este paso: la próxima auditoría revisará los mismos archivos.

   ```sh
   python3 <carpeta de esta skill>/scripts/audit.py --root <carpeta> save
   ```

8. Haz un solo commit con la documentación, la deuda y `.codepso/audit.yml`: `docs(knowledge): audit the documentation`.

## Reglas

- No cambies el código.
- No escribas en `docs/knowledge/` sin la decisión del usuario.
- `.codepso/audit.yml` solo lo escribe `audit.py save`.

## Al terminar

Entrega: las features corregidas, la deuda registrada y `.codepso/audit.yml` con el commit revisado de cada proyecto, en un commit.
Comprueba: que `audit.py files` ya no liste archivos.
Informa: las diferencias encontradas, qué se decidió en cada una, los documentos cambiados y el commit.

Por ejemplo, si alguien cambió a mano el mínimo de canje de 1000 a 1200 puntos y el usuario elige el código, la regla de la feature Puntos pasa a 1200 y la próxima auditoría empieza después de ese cambio.

## Recursos

- [audit.py](scripts/audit.py) — lista los archivos cambiados desde la última auditoría y guarda el commit revisado.
