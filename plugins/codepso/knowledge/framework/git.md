# Git

Ramas, commits y pull requests en un proyecto con Compass. Compass trabaja siempre con git y [GitHub CLI](#github-cli): [Activation](activation.md) los comprueba antes de cada skill con el script Repository. Estas reglas tienen prioridad sobre las convenciones de git que el proyecto usara antes. Si una herramienta del proyecto rechaza el formato, como una regla de protección de ramas o un validador de commits, no la desactives ni la evites: informa al usuario para que la ajuste.

## Repositorio al día

Antes de una phase que planifica o documenta, comprueba que el trabajo empiece desde la rama principal actualizada. La rama principal es la que define el remoto (`git symbolic-ref refs/remotes/origin/HEAD`), no necesariamente `main`.

Con `Git: sin remoto` en la salida de Repository, sigue [Repositorio sin remoto](#repositorio-sin-remoto) en lugar de estos pasos.

1. Comprueba la rama actual, si está atrasada respecto al remoto (`git fetch` y `git status`) y si hay cambios sin commit. Si Repository muestra la línea `Sin subir`, sigue antes [Trabajo sin subir](#trabajo-sin-subir).
2. Si estás en otra rama o la rama principal está atrasada, propón cambiar a la rama principal y actualizarla con `git pull`. Estar en otra rama puede ser intencional: si el usuario prefiere seguir ahí, continúa.
3. Si hay cambios sin commit en otra rama, propón antes un [commit provisional](#commits-provisionales) en esa rama.
4. No cambies de rama, no hagas commits ni actualices sin la aprobación del usuario.

## Repositorio sin remoto

Mientras el repositorio no tiene remoto, Repository responde `Git: sin remoto`, y estas reglas reemplazan a las de las demás secciones:

- **Repositorio al día:** comprueba solo si hay cambios sin commit. No busques la rama principal del remoto ni propongas actualizarla.
- **Commits:** hazlos igual, pero sin push. Al terminar cada commit de planificación, informa: «El commit quedó solo en este equipo: el repositorio todavía no tiene remoto.»
- **Ramas y pull requests:** no preguntes por una rama nueva ni ofrezcas pull request: trabaja en la rama actual, que con `git init` suele ser `main`.
- **Release en la rama principal:** basta con que los cambios estén en commits.

Cuando se crea el repositorio en GitHub, se agrega el remoto con `git remote add origin <dirección>`. Desde entonces Repository responde `Git: GitHub` y muestra el trabajo acumulado, como indica [Trabajo sin subir](#trabajo-sin-subir).

## Trabajo sin subir

Con `Git: GitHub`, Repository muestra `Sin subir: <n> commits en <rama>` si la rama actual tiene commits que no están en el remoto, también cuando la rama todavía no existe en GitHub.

1. Propón subirlos: «La rama `<rama>` tiene <n> commits sin subir a GitHub. ¿Los subo con `git push -u origin <rama>`?», y espera la respuesta. Sin la aprobación, no continúes.
2. Con la aprobación, ejecuta el push. Si el repositorio de GitHub estaba vacío, ejecuta después `git remote set-head origin --auto`, para que la rama principal sea la que acabas de publicar.

## Ramas

En SDD, crea una rama por release, desde la rama principal actualizada: `<tipo>/<change>/<release>`, con los nombres de las carpetas del change y de la release. Por ejemplo, `feat/pagos-en-linea/01-aceptar-pagos-con-tarjeta`. El tipo es el de [commits](#commits) que mejor describe la release.

Un [quick-change](../sdd/rules.md#quick-change) no tiene releases: su rama es `<tipo>/<change>`, como `feat/mostrar-apellido`. En este documento, lo que se dice de una release se aplica también al quick-change.

Si un quick-change [pasa a completo](../sdd/rules.md#cuando-deja-de-ser-sencillo) con su rama sin fusionar, su primera release sigue en esa rama, con el mismo nombre. Al retomarla, trae la rama principal con `git merge`. En la carpeta del change, deja los documentos como están en la rama principal: si `plan.md` da conflicto, elimínalo, porque su contenido ya está en `discover.md`.

Fuera de SDD, usa `<tipo>/<descripción-breve>`, en minúsculas y con guiones.

Una rama de dos niveles no coincide con un patrón como `feat/*`. En las reglas de CI o de protección de ramas, usa `feat/**`.

## Commits

Usa [Conventional Commits 1.0](https://www.conventionalcommits.org/es/v1.0.0/): `<tipo>(<alcance>): <descripción>`.

| Tipo | Cuándo |
| --- | --- |
| `feat` | Comportamiento nuevo |
| `fix` | Corrección de un error |
| `refactor` | Reorganización sin cambiar el comportamiento |
| `perf` | Mejora de rendimiento |
| `test` | Solo pruebas |
| `docs` | Solo documentación |
| `build`, `ci` | Dependencias, empaquetado o integración continua |
| `chore` | Mantenimiento que no encaja en los anteriores |

- El alcance es el área del código que cambia, como un módulo o un componente, en minúsculas: `checkout`, `auth`. No uses el nombre del change: el change se elimina al cerrarlo, y el commit queda en el historial. Omite el alcance si el cambio no tiene un área clara.
- La descripción va en el idioma `default` del proyecto, según [Language](language.md#idioma-del-proyecto), en imperativo, empieza en minúscula y no lleva punto final. La primera línea tiene como máximo 72 caracteres.
- Si hace falta explicar el motivo, agrégalo en el cuerpo, separado por una línea en blanco.
- Un cambio que rompe lleva `!` después del tipo y el pie `BREAKING CHANGE: <qué cambia>`.

En SDD, haz un commit por tarea, después de que pase su comprobación. Incluye el código de la tarea y su marca `- [x]` en el `tasks.md`. Si la comprobación falla, corrige antes de hacer el commit. Una tarea que no cambia archivos, como una configuración en una consola externa, no lleva commit.

```text
feat(orders): marcar el pedido como pagado al aprobarse el pago
feat(checkout): mostrar la confirmación del pago
test(checkout): cubrir un pago rechazado
```

### Commits provisionales

Para cambiar de rama con una tarea a medias, haz un commit provisional con el tipo y el alcance de la tarea y ` (in progress)` al final de la descripción: `feat(checkout): mostrar la confirmación del pago (in progress)`. Al retomar la rama, termina la tarea, comprueba su resultado y reemplaza el commit provisional por el definitivo con `git commit --amend`. Si la rama ya estaba publicada, no lo reemplaces: agrega el commit definitivo.

### Commits de planificación

Al terminar un stage que crea o cambia documentos de SDD, menos Design, que se aprueba y guarda con Tasks, haz un commit con esos documentos en la rama principal y publícalo con push; con `Git: sin remoto`, sigue [Repositorio sin remoto](#repositorio-sin-remoto). El alcance es la carpeta de documentos y la descripción nombra el change: `docs(changes): specify release 01 of pagos-en-linea`, o `docs(knowledge): close pagos-en-linea` al cerrar un change, que incluye el `CHANGELOG.md` de la raíz. Si la rama principal está protegida y rechaza el push, avisa al usuario.

## Pull requests

Con `Git: sin remoto` no hay pull requests, según [Repositorio sin remoto](#repositorio-sin-remoto). Cuando una release termina en su rama, pide confirmación para subir la rama y abrir el pull request hacia la rama principal. No lo fusiones.

- Título: `<tipo>(<alcance>): <título de la release>`, como `feat(checkout): Aceptar pagos con tarjeta`, con el alcance de [commits](#commits).
- Descripción, en el idioma `default`: el change y la release a los que pertenece, el objetivo de la release, sus criterios de aceptación, las tareas, la evidencia de las comprobaciones y la ruta de la carpeta de la release.

Ábrelo con [GitHub CLI](#github-cli).

## Release en la rama principal

Antes de verificar una release, comprueba que su trabajo esté en la rama principal:

1. Busca la rama de la release según [Ramas](#ramas), local o remota, y su pull request con `gh pr list --head <rama> --state all`.
2. Si hay rama, comprueba que su pull request esté fusionado con `gh pr view <rama> --json state`. No uses `git branch --merged`: no detecta los pull requests fusionados con *squash*. Si no está fusionado, detente y avisa: «El pull request de `<rama>` no está fusionado. Revísalo y fusiónalo antes de verificar.»
3. Si no hay rama, comprueba con `git status` que los cambios de la release estén en commits y que la rama principal no tenga commits sin publicar. Si no, detente e indica qué falta. Con `Git: sin remoto`, sigue [Repositorio sin remoto](#repositorio-sin-remoto).
4. Cambia a la rama principal y actualízala con `git pull` antes de verificar.

## Workspace

En un [workspace](../okf/directory-structure/workspace.md), cada proyecto de `projects/<path>/` es un repositorio propio. Las reglas anteriores se aplican a cada repositorio con estos ajustes. Los proyectos de una release son los de la línea `**Proyectos:**` de su `index.md`.

- **Repositorio al día:** primero ejecuta Repository con los proyectos de la release; si falla, informa su lista y detente:

  ```sh
  python3 <carpeta de la skill setup>/scripts/repository.py --root <workspace> --projects <claves>
  ```

  Después compruébalo en el repositorio del workspace y en el de cada proyecto de la release, con `git -C projects/<path>`. Informa en una sola lista lo que esté atrasado o tenga cambios sin commit.
- **Ramas:** pregunta una sola vez si se trabaja en una rama nueva o en la rama actual; la respuesta vale para todos los proyectos de la release. Con una rama nueva, créala con el mismo nombre en cada proyecto, según [Ramas](#ramas). Por ejemplo, la release `01-cobrar-por-transferencia` del change `transferencias`, que toca web y backend, usa `feat/transferencias/01-cobrar-por-transferencia` en los dos.
- **Commits:** el commit de cada tarea va en el repositorio de su proyecto, el de la sección del `tasks.md` donde está la tarea: `git -C projects/backend commit`. Los documentos del change, incluido el `tasks.md` con la tarea marcada, van en el repositorio del workspace, en un commit aparte con la misma descripción.
- **Pull requests:** abre uno por proyecto con cambios, con el mismo título. La descripción de cada uno enlaza los pull requests de los demás proyectos de la release.
- **Release en la rama principal:** compruébalo en cada proyecto de la release. Si un pull request no está fusionado, detente y nómbralo: «El pull request de `<rama>` en `backend` no está fusionado. Revísalo y fusiónalo antes de verificar.»

## GitHub CLI

Para abrir un pull request o consultar su estado se usa GitHub CLI (`gh`) con la sesión iniciada. Es obligatoria: [Activation](activation.md) la comprueba antes de cada skill con el script Repository, que se detiene si falta y enlaza la guía [Requirements](https://github.com/codepso/compass-plugin/blob/main/docs/resources/guides/installation/requirements.md) de Codepso Compass.
