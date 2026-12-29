# Preparar un proyecto

Compass se configura una sola vez por proyecto. Después de eso, cualquier persona del equipo que tenga Compass instalado puede trabajar con él.

## Qué necesitas

- [Compass instalado](../installation/compass.md) en Claude Code o Codex.
- Git, Python 3.10 o posterior y GitHub CLI con la sesión iniciada. La guía [Requirements](../installation/requirements.md) explica cómo comprobar e instalar cada uno.
- Un proyecto que sea un repositorio de git. Si todavía no lo es, Compass te ofrece crearlo al configurarlo. No hace falta que ya esté en GitHub: mira [Trabajar antes de tener el repositorio en GitHub](no-remote.md).

## Un repositorio, un proyecto

Compass trabaja en la carpeta principal del repositorio, la que tiene la carpeta oculta `.git`. Ahí debe estar su configuración. Por ejemplo:

| Carpeta | ¿Funciona? |
| --- | --- |
| `tienda/`, con `.git` y `.codepso/config.yaml` | Sí |
| `tienda/src/`, dentro de `tienda/` | Sí: Compass trabaja con `tienda/` |
| `empresa/tienda/`, con `.codepso/config.yaml`, pero el `.git` está en `empresa/` | No: `tienda/` no es la raíz de su repositorio |

Un [workspace](workspace.md) cumple la misma regla: el workspace y cada uno de sus proyectos tienen su propio repositorio.

## Configurar Compass

Abre el proyecto y escribe `/codepso:setup`. También puedes decir «Configura Compass en este proyecto».

1. Compass te pregunta en qué idioma escribirá, si no lo deduce del proyecto.
2. Te dice qué va a agregar y pide tu aprobación.
3. Con tu aprobación, crea la configuración y las reglas para el agente.

Tu código no cambia. Lo que se crea o se modifica es esto:

| Archivo | Para qué sirve |
| --- | --- |
| `.codepso/config.yaml` | Activa Compass en el proyecto y guarda el idioma. Lo explica [Los archivos de configuración](configuration.md). |
| `docs/rules.md` | Las reglas del proyecto. Puedes cambiarlas, y se aplican con o sin Compass. |
| `.codepso/rules.md` | Las reglas de Compass. No lo edites: Setup lo reemplaza. |
| `AGENTS.md` y `CLAUDE.md` de la raíz | Solo se les agrega el enlace a esas reglas. El resto de su contenido no cambia. |

## Crear la estructura de la documentación

Al terminar, Compass sigue con `/codepso:okf-create`, que crea las carpetas de `docs/`. Te muestra qué va a crear y espera tu aprobación.

| Carpeta | Qué guarda |
| --- | --- |
| `docs/knowledge/` | Cómo funciona hoy el producto. Compass la escribe al cerrar cada trabajo. |
| `docs/changes/` | Los trabajos en curso. Cada uno tiene su carpeta mientras dura. |
| `docs/research/` | Investigaciones que sirven para decidir. |
| `docs/resources/` | Guías y material de apoyo para personas. |

## Si el proyecto ya tiene documentación

Si `docs/` ya tiene documentos, Compass no los borra. Antes de crear la estructura, `okf-organize` los pasa a `docs/triage/`, una carpeta de espera, y corrige los enlaces que apuntaban a ellos.

Lo que está en `docs/triage/` no se toma como vigente, porque puede estar desactualizado. Después se revisa uno por uno: una guía va a `docs/resources/`, una investigación a `docs/research/` y lo que describe el producto a `docs/knowledge/`. Cuando `docs/triage/` queda vacía, la organización terminó.

Si `docs/knowledge/` ya tiene su propia organización, Compass te propone conservarla. En ese caso, al cerrar cada trabajo, actualiza esos documentos en lugar de crear otros.

## Siguiente paso

El proyecto está listo. Para empezar un trabajo, escribe `/codepso:compass new` o cuéntale tu idea al agente. Compass te propone si es un [trabajo grande](full-change.md) o un [trabajo sencillo](quick-change.md).
