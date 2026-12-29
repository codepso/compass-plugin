# Si Compass se detiene

Antes de cada paso, Compass comprueba que el proyecto esté listo. Si falta algo, se detiene sin cambiar nada y muestra un mensaje que empieza con `Error:`. Busca el mensaje en esta página: cada uno dice cómo resolverlo.

Después de resolverlo, vuelve a pedir el mismo paso.

## Lo que falta instalar

| Mensaje | Qué hacer |
| --- | --- |
| `Codepso Compass necesita git, y no está instalado.` | Instala git según [Requirements](../installation/requirements.md#git). |
| `Codepso Compass necesita GitHub CLI (gh), y no está instalado.` | Instala GitHub CLI según [Requirements](../installation/requirements.md#github-cli). |
| `GitHub CLI (gh) no tiene una sesión iniciada.` | Ejecuta `gh auth login` y sigue los pasos de [Requirements](../installation/requirements.md#iniciar-sesión). |
| `git config user.name está vacío` | Configura tu nombre según [Requirements](../installation/requirements.md#configurar-tu-nombre). Compass lo usa para registrar quién crea cada change. |

## El repositorio

| Mensaje | Qué hacer |
| --- | --- |
| `Este proyecto no es un repositorio de git.` | Ejecuta `git init` en la carpeta del proyecto. Al configurar Compass, `setup` te ofrece hacerlo. |
| `La carpeta del proyecto debe ser la raíz de su repositorio` | Configura Compass en la carpeta que tiene `.git`. Compass trabaja un proyecto por repositorio: lo explica [Preparar un proyecto](setup.md#un-repositorio-un-proyecto). |
| `Por ahora, Compass solo admite repositorios en GitHub.` | El remoto `origin` apunta a otro servidor, o el repositorio tiene remotos pero ninguno se llama `origin`. Usa un repositorio de GitHub como `origin`. |

Si el repositorio todavía no tiene remoto, no es un error: Compass trabaja con commits locales, como explica [Trabajar antes de tener el repositorio en GitHub](no-remote.md).

## La configuración

| Mensaje | Qué hacer |
| --- | --- |
| `.codepso/config.yaml: schema_version debe ser 1` | Escribe `schema_version: 1` en la primera línea. |
| `.codepso/config.yaml: claves desconocidas: …` | Quita los campos que nombra el mensaje. Los campos válidos están en [Los archivos de configuración](configuration.md#configyaml). |
| `.codepso/config.yaml: language.default no es un código de idioma` | Usa un código como `es`, `en` o `pt-BR`. |
| `.codepso/workspace.yml: web y admin usan el mismo path: web` | Cada proyecto necesita su propia carpeta en `projects/`. Corrige el `path` de uno de ellos. |

Si Compass dice que el proyecto no está configurado, ejecuta `/codepso:setup`.

## Las phases y los stages

| Qué pasa | Qué hacer |
| --- | --- |
| Compass dice que falta terminar un stage anterior | Escribe `/codepso:compass next`: te propone el que falta. |
| Compass muestra commits sin subir a GitHub y espera | Aprueba el push, o súbelos tú con `git push`. Compass no continúa con trabajo sin subir. |
| La comprobación de una release da `No cumple` | Compass te dice a qué stage volver para corregirlo. Lo explica [Hacer un trabajo grande](full-change.md#verify). |
| Un quick-change dejó de ser sencillo | Elige si pasarlo a trabajo grande o dejar fuera lo que lo complica. Lo explica [Hacer un trabajo sencillo](quick-change.md#cuando-deja-de-ser-sencillo). |

## El workspace

| Mensaje | Qué hacer |
| --- | --- |
| `` `backend` no está en `projects/backend`. Clónalo antes de migrar `` | Descarga el proyecto en esa carpeta. |
| `` `backend` no usa Compass. Configúralo con setup antes de migrar `` | Abre el proyecto y ejecuta `/codepso:setup`. |
| `` `backend` tiene changes abiertos: … Ciérralos antes de migrar `` | Cierra esos changes con `/codepso:sdd-close` y vuelve a migrar. |
| `el workspace tiene cambios sin commit` | Haz el commit de esos cambios en el workspace y vuelve a migrar. |
| `Crea el change desde el workspace …` | El change toca otros proyectos: créalo desde la carpeta del workspace. |
| `Modificaste … que usan otros proyectos. Continúa desde el workspace` | El archivo está en la lista `shared` del proyecto. Sigue el trabajo desde el workspace. Lo explica [Trabajar con varios proyectos](workspace.md#trabajar-dentro-de-un-proyecto-migrado). |
