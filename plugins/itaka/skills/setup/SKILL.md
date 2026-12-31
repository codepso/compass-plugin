---
name: setup
description: >-
  Itaka: Configurar Itaka en un proyecto: crear .itaka/config.yaml,
  que activa Itaka, y las reglas docs/rules.md y .itaka/rules.md, enlazadas desde el AGENTS.md raíz.
  Después continúa con okf-create, que completa la estructura de docs/.
  Usar al invocarla o cuando se pida explícitamente configurar o inicializar Itaka,
  o al continuar ese trabajo.
  No usar por «activar OKF» ni por solicitudes genéricas.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Configurar Itaka en un proyecto

## Antes de empezar

Requiere un proyecto objetivo. La existencia de una configuración válida activa Itaka en el proyecto; no preguntes qué activar.

- La raíz del proyecto es la raíz de su repositorio de git, la carpeta que tiene `.git`. Usa la que indique el usuario o, si no indica ninguna, la del repositorio del directorio de sesión o, si no está en un repositorio, ese directorio. El script comprueba que lo sea y que haya git y GitHub CLI.
- Si Python 3.10 o posterior no está disponible, informa y detente: «Itaka necesita Python 3.10 o posterior. Consulta cómo instalarlo en la guía [Requirements](https://github.com/codepso/itaka/blob/main/docs/resources/guides/installation/requirements.md).»

## Pasos

1. Determina el idioma del proyecto, como código (`es`, `en`, `pt`): el que indique el usuario; si no, `language.default` de `.itaka/config.yaml`; si no, el que exijan las instrucciones del proyecto o el de su documentación. Si no está claro, pregunta. Para `docs/changes/` se usa el mismo idioma, salvo que el usuario pida otro.

   Determina también el idioma de los nombres en el código, como los de componentes, funciones y variables: el que indique el usuario; si no, `language.code` de `.itaka/config.yaml`; si no, el que exijan las instrucciones del proyecto o el que ya usan los nombres de su código; si no hay código, `en`. Si el código mezcla idiomas, pregunta cuál usar.
2. Comprueba qué falta con el comando siguiente, que no escribe nada. Agrega `--changes-language <código>` solo si el usuario pidió otro idioma para `docs/changes/`.

   ```sh
   python3 <carpeta de esta skill>/scripts/setup.py --root <proyecto> --language <código> --code-language <código> --check
   ```

   Si el script informa que el proyecto no es un repositorio de git, pregunta solo esto y espera la respuesta: «La carpeta `<proyecto>` todavía no es un repositorio de Git, e Itaka lo necesita. ¿Lo creo con `git init` y continúo? No sube nada a GitHub.» Si acepta, ejecuta `git -C <proyecto> init` y repite la comprobación. Si no, detente.

   Si el script informa otro error, explícalo y detente. No reemplaces `.itaka/config.yaml` ni busques otra raíz para eludirlo.

   Si el proyecto tiene `.itaka/workspace.yml`, es un workspace. Comprueba también ese archivo con el script `catalog.py` de la skill `okf-create`, que no escribe nada. Si informa un error, explícalo y detente: Itaka no crea ni corrige `workspace.yml`, que pertenece a Codepso CLI o al usuario. Si `okf-create` no está disponible, omite esta comprobación: `okf-create` la hace antes de escribir.

   ```sh
   python3 <carpeta de esta skill>/../okf-create/scripts/catalog.py --root <proyecto> --check
   ```
3. Si el script informa cambios pendientes o una propuesta, haz una sola pregunta y espera la respuesta. Usa este texto y nombra solo lo que vas a crear o cambiar: «Voy a crear las reglas del proyecto en `docs/rules.md` y las de Itaka en `.itaka/rules.md`, y a enlazarlas desde `AGENTS.md` y `CLAUDE.md`. El resto de tus archivos no cambia. ¿Continúo?»
   - Si cambia `.itaka/config.yaml`, agrega antes de «¿Continúo?»: «Itaka escribirá en <idioma>, también en `docs/changes/`, y los nombres en el código, como componentes y variables, irán en <idioma de code>. Puedes cambiarlo después en `.itaka/config.yaml`.» Si los changes van en otro idioma, nombra cada uno: «Itaka escribirá en <idioma> los changes de `docs/changes/` en <idioma de changes> y los nombres en el código en <idioma de code>.»
   - Si el script muestra `propuesta: docs/knowledge/ tiene documentación propia`, agrega antes de «¿Continúo?»: «`docs/knowledge/` ya tiene su propia organización (<lo que nombra el script>). Itaka la conservará y actualizará esos documentos al cerrar cada change, en lugar de crear `features/`.» Con la aprobación, agrega `--own-knowledge` al comando del paso 4.
   - Solo si el proyecto publica `docs/` como página web (por ejemplo, con MkDocs, Docusaurus o GitHub Pages), agrega antes de «¿Continúo?»: «Este proyecto publica `docs/` como página web, así que `docs/rules.md` también podría publicarse.» Si no la publica, no menciones esas herramientas.
4. Con la aprobación, ejecuta el mismo comando sin `--check`. La petición autoriza los cambios solicitados, salvo la confirmación del paso 3; no repitas una aprobación ya proporcionada.
5. Por cada línea `traducir: <archivo>` del script, traduce al idioma del proyecto lo que acaba de escribir en ese archivo. No traduzcas las rutas, los nombres de archivos, las marcas `BEGIN:itaka` y `END:itaka`, ni el resto del archivo. `.itaka/rules.md` queda siempre en español.

No crees, muevas ni cambies otros archivos. No instales herramientas ni ejecutes otras skills, salvo la del [siguiente paso](#siguiente-paso).

## Al terminar

Informa el proyecto y lo que hizo el script: lo creado o completado, o que Itaka ya estaba configurado. La salida del script es la única fuente de lo que cambió.

### Siguiente paso

Continúa según la línea `siguiente:` del script, sin preguntar antes y sin sugerir alternativas:

- **`okf-create`:** continúa con la skill `okf-create` de Itaka. Si `docs/` ya tiene documentos, ella empieza por `okf-organize`; después muestra qué creará y pide la aprobación.
- **`ninguno`:** la estructura de `docs/` ya existe; no sugieras nada.

Si la skill no está disponible, indica que el siguiente paso es ejecutarla.

## Recursos

- [Setup](scripts/setup.py) — comprueba y escribe la configuración, las reglas, sus enlaces y el siguiente paso; ejecútalo en los pasos 2 y 4.
- [Repository](scripts/repository.py) — comprueba git, la raíz del repositorio, GitHub CLI y el remoto; lo usan Setup y Activation, así que no hace falta ejecutarlo aparte.
- [Plantilla de configuración](assets/config-template.yaml) — contenido de `.itaka/config.yaml` que escribe el script.
- [Esquema de configuración](assets/config.schema.json) — formato de `.itaka/config.yaml`, que el script comprueba.
- [Reglas del proyecto](assets/project-rules.md) — contenido de `docs/rules.md`; el script lo crea solo si falta.
- [Reglas de Itaka](assets/itaka-rules.md) — contenido de `.itaka/rules.md`; el script lo mantiene igual a este archivo.
- [Plantilla raíz](assets/root-agents-template.md) — enlaces a las reglas que el script agrega al `AGENTS.md` raíz. En un proyecto en español, también actualiza ese bloque.
