# Convert quick-change

Pasa un [quick-change](../../../knowledge/sdd/rules.md#quick-change) a change completo, sin perder su plan ni el trabajo programado.

## Pasos

1. Lee el `overview.md` y el `plan.md` del change. Si el `overview.md` no tiene `**Type:** quick-change`, ya es completo: dilo y detente. No cambies código ni deshagas commits.
2. Identifica el motivo: la regla que deja de cumplirse y por qué, o lo que dijo el usuario.
3. Comprueba el [repositorio al día](../../../knowledge/framework/git.md#repositorio-al-día). La conversión se hace en la rama principal, sin tocar la rama de trabajo. Si hay una rama `<tipo>/<change>` sin fusionar, en este repositorio o en un proyecto de la línea `**Proyectos:**` de `plan.md`, agrega `--branch <rama>` al comando siguiente.
4. Muestra qué haría el script, que no escribe nada con `--check`:

   ```sh
   python3 <carpeta de sdd-start>/scripts/convert.py --root <proyecto> --change <change> --reason "<motivo>" --check
   ```

   Presenta el motivo, los archivos que se crean y el que se elimina, las tareas terminadas y su rama. Espera la aprobación explícita. Sin ella, no cambies ningún archivo.
5. Con la aprobación, ejecuta el mismo comando sin `--check`. Si falla, muestra su mensaje y detente. Si el idioma de los changes no es `es`, traduce a él lo que escribió el script, sin cambiar los títulos.
6. Haz el [commit de planificación](../../../knowledge/framework/git.md#commits-de-planificación).
7. Continúa Discover con [Start planning](start-planning.md), desde el `discover.md` que escribió el script. Pregunta solo por lo que complicó el trabajo y no repitas lo que el plan ya acordó. Escribe en `discover.md` lo que se decida y corrige lo que el motivo desmienta, como una regla que ya no se cumple.

## Resultado

Informa que el change es completo y está en Discover, qué tareas ya están terminadas y en qué rama, y qué falta decidir.
