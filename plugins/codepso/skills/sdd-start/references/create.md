# Create

## Antes de empezar

Lee y modifica solo archivos del proyecto objetivo y del plugin. No busques ejemplos en otras carpetas o proyectos.

Entradas: descripción del requerimiento y proyecto donde se planificará.
Si el proyecto es ambiguo, pregúntalo y espera la respuesta antes de crear nada.

## Pasos

1. Si el usuario aún no contó su idea, pregunta: «Cuéntame tu idea, requerimiento o tarea», y espera la respuesta.
2. Comprueba en el código las cuatro [reglas del quick-change](../../../knowledge/sdd/rules.md#quick-change). Lee solo lo necesario para saberlo. Si se cumplen todas, propón un quick-change; si no, el change completo. Si el usuario ya eligió uno de los dos, no vuelvas a preguntarle el tipo: comprueba las reglas igual y consúltalo solo si eligió un quick-change y alguna no se cumple.
3. Deduce el nombre de la carpeta según [Nombre de la carpeta](../../../knowledge/framework/rules.md#nombre-de-la-carpeta) y preséntalo al usuario junto con el objetivo, resumido en una a tres frases con sus palabras y sin añadir alcance, y al tipo, con la evidencia de cada regla en una línea. Haz una sola pregunta para todo. Si la descripción es extensa o admite varios enfoques, presenta 2 o 3 opciones de nombre. Espera su aprobación antes de crear nada.
4. Si el `.codepso/config.yaml` del proyecto tiene `migrated: true` en su sección `workspace`, el proyecto está [migrado a un workspace](../../../knowledge/okf/directory-structure/workspace.md#trabajar-en-un-proyecto-migrado). Pregunta: «Este proyecto está migrado al workspace `<id>`. ¿El change toca solo este proyecto?», y espera la respuesta. Con un no, no crees el change: muestra «Crea el change desde el workspace `<id>`: <repository>» y detente. Con un sí, agrega `--only-this-project` al comando del paso siguiente, que registra quién lo autorizó. En otro proyecto, no preguntes ni uses esa opción.
5. Con la aprobación, ejecuta el comando siguiente. No leas ni redactes los archivos antes de que los cree: el script crea los que faltan, nunca sobrescribe, enlaza el change en `docs/changes/index.md` y agrega su fila al [historial de changes](anatomy.md#historial-de-changes). Si `git config user.name` está vacío, falla sin crear nada: muestra el mensaje y detente.

   ```sh
   python3 <carpeta de sdd-start>/scripts/create_structure.py --root <proyecto> --change <carpeta> --objective "<objetivo>" --summary "<descripción breve>"
   ```

   Si el usuario eligió un quick-change, agrega `--quick`.

   La descripción breve es una frase que acompaña el enlace en `docs/changes/index.md`. Si el nombre de la carpeta contiene siglas o nombres propios, agrega `--title "<título>"` con su forma habitual, según los [títulos de OKF](../../../knowledge/okf/rules.md#títulos-e-índices): `pagos-qr` → `Pagos QR`. Si Python 3.10 o posterior no está disponible, informa y detente. El nombre de la carpeta y el título van en el [idioma `default`](../../../knowledge/framework/language.md#idioma-del-proyecto). Si el idioma de los changes no es `es`, escribe en él el objetivo y la descripción, y traduce el contenido que el script acaba de escribir, sin cambiar los títulos.
6. En un quick-change, continúa con [Plan](../../sdd-propose/references/plan.md) sin que el usuario lo pida.

## Reglas

- No investigues más de lo que exige el paso 2 ni propongas releases, alcance o diseño. Esas tareas pertenecen a otros stages.
- No implementes código.

## Al terminar

Informa la ruta del change, lo creado, lo que ya existía y los avisos del script. En un change completo, continúa en [Discover](discover.md). La salida del script es la única fuente de lo que se creó: no ejecutes comprobaciones adicionales ni atribuyas otros archivos a esta ejecución.

## Recursos

- [Create structure](../scripts/create_structure.py) — crea la estructura base del change; ejecútalo en el paso 5.
- [Anatomy](anatomy.md) — describe la estructura que crea el script; no hace falta leerlo para crearla.
- [Structure template](../assets/structure-template.md) — árbol que crea el script.
- [Overview template](../assets/overview-template.md) y [Quick overview template](../assets/quick-overview-template.md) — plantillas del `overview.md` que usa el script.
