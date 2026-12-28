# Language

Idioma del contenido que Compass escribe en un proyecto.

## Idioma del proyecto

`language` en `.codepso/config.yaml` define el idioma de cada parte del proyecto con códigos como `es`, `en` o `pt`. Lo define [Setup](../../skills/setup/SKILL.md).

```yaml
language:
  default: en
  changes: es
```

| Clave | Se aplica a | Sin la clave |
| --- | --- | --- |
| `default` | Todo, salvo lo que tenga su propia clave | `es` |
| `changes` | Todo lo que está en `docs/changes/` | El de `default` |

## Qué se escribe en ese idioma

Todo lo que Compass crea o agrega en el proyecto: documentos, plantillas, instrucciones de `AGENTS.md`, agentes, skills, comentarios y textos del código. El código y sus comentarios usan siempre `default`, aunque la tarea venga de un change. Los nombres de carpetas y archivos también, y los títulos que salen de ellos los siguen: con `default: en` y `changes: es`, la release `01-accept-card-payments/` se titula `# Accept card payments`, aunque su contenido esté en español. Si las instrucciones del proyecto piden otro idioma para algo concreto, como el texto visible para sus usuarios, síguelas.

`.codepso/rules.md` es de Compass y va siempre en español: Setup lo mantiene igual al del plugin.

La conversación sigue en el idioma del usuario.

## Cómo traducir

Si el idioma de la carpeta donde escribes no es `es`:

- Traduce el contenido de las plantillas al escribirlo. No cambies las plantillas del plugin.
- Si un script crea o amplía archivos, traduce después solo lo que acaba de escribir.
- Conserva sin traducir las rutas, los nombres de archivos y carpetas, los comandos, el código, las claves, los nombres de las skills y las marcas de Compass, como `<!-- BEGIN:codepso-compass:… -->` o `DO NOT EDIT`.
- No traduzcas el contenido que ya existía, salvo que el usuario lo pida.
- Al pasar contenido de `docs/changes/` a otra carpeta, como al cerrar un change, tradúcelo al idioma de destino. Cuando una regla pide copiar un texto sin cambios, conserva su significado y tradúcelo si el idioma cambia.

## Términos equivalentes

Las reglas de Compass nombran títulos y valores en español. En el proyecto, escríbelos y reconócelos por su traducción al idioma de la carpeta, como los estados del `overview.md` de un change. Usa en todo el proyecto la misma; en inglés, estas:

| Español | Inglés |
| --- | --- |
| `Pendiente` | `Pending` |
| `En progreso` | `In progress` |
| `Terminado` | `Done` |
| `Cumple` | `Met` |
| `No cumple` | `Not met` |
| `Opcional` | `Optional` |
