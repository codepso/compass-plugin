# Language

Idioma del contenido que Itaka escribe en un proyecto.

## Idioma del proyecto

`language` en `.itaka/config.yaml` define el idioma de cada parte del proyecto con códigos como `es`, `en` o `pt`. Lo define [Setup](../../skills/setup/SKILL.md).

```yaml
language:
  default: en
  changes: es
  code: en
```

| Clave | Se aplica a | Sin la clave |
| --- | --- | --- |
| `default` | Todo, salvo lo que tenga su propia clave | `es` |
| `changes` | Todo lo que está en `docs/changes/` | El de `default` |
| `code` | Los [nombres en el código](#nombres-en-el-código) | El de `default` |

## Qué se escribe en ese idioma

Todo lo que Itaka crea o agrega en el proyecto: documentos, plantillas, instrucciones de `AGENTS.md`, agentes, skills, y los comentarios y textos del código. Los comentarios y textos del código usan siempre `default`, aunque la tarea venga de un change. Los nombres de carpetas y archivos de la documentación también, y los títulos que salen de ellos los siguen: con `default: en` y `changes: es`, la release `01-accept-card-payments/` se titula `# Accept card payments`, aunque su contenido esté en español. Si las instrucciones del proyecto piden otro idioma para algo concreto, como el texto visible para sus usuarios, síguelas.

`.itaka/rules.md` es de Itaka y va siempre en español: Setup lo mantiene igual al del plugin.

La conversación sigue en el idioma del usuario.

## Nombres en el código

Los nombres en el código, como los de componentes, funciones, variables y archivos de código, van en el idioma de `language.code`. Sin `code`, usa `default`. No renombres lo que ya existe, salvo que el usuario lo pida.

## Cómo traducir

Si el idioma de la carpeta donde escribes no es `es`:

- Traduce el contenido de las plantillas al escribirlo. No cambies las plantillas del plugin.
- Si un script crea o amplía archivos, traduce después solo lo que acaba de escribir.
- Conserva sin traducir las rutas, los nombres de archivos y carpetas, los comandos, el código, las claves, los nombres de las skills y las marcas de Itaka, como `<!-- BEGIN:itaka:… -->` o `DO NOT EDIT`.
- No traduzcas el contenido que ya existía, salvo que el usuario lo pida.
- Al pasar contenido de `docs/changes/` a otra carpeta, como al cerrar un change, tradúcelo al idioma de destino. Cuando una regla pide copiar un texto sin cambios, conserva su significado y tradúcelo si el idioma cambia.

## Términos equivalentes

Las reglas de Itaka nombran títulos y valores en español. En el proyecto, escríbelos y reconócelos por su traducción al idioma de la carpeta, como los estados del `overview.md` de un change. Usa en todo el proyecto la misma; en inglés, estas:

| Español | Inglés |
| --- | --- |
| `Pendiente` | `Pending` |
| `En progreso` | `In progress` |
| `Terminado` | `Done` |
| `Cumple` | `Met` |
| `No cumple` | `Not met` |
| `Opcional` | `Optional` |
