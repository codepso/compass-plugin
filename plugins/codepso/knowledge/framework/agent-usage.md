# Agent usage

Cómo debe una skill encargar un trabajo a un rol. Cada rol se define en `agents/<rol>.md` del plugin.

## Pasos

1. Si tienes disponible un agente cuyo nombre es exactamente `codepso:<rol>`, úsalo sin cambiar su modelo. Un agente con otro nombre, aunque se parezca, no sirve.
2. Si no, crea un subagente sin heredar la conversación y pásale como tarea el texto que sigue a la cabecera de `agents/<rol>.md`, con el modelo y el esfuerzo de la tabla de modelos.
3. Si el modelo de la tabla no está disponible, usa el modelo heredado y avísalo.
4. Si no puedes delegar, avisa y no hagas el trabajo del rol sin permiso del usuario.

Encarga en paralelo solo tareas independientes que no escriban los mismos archivos.

## Modelos

Se usa solo en el paso 2. Cada rol nuevo agrega su fila.

| Rol | Modelo | Esfuerzo |
| --- | --- | --- |

## Ejemplo

Ilustrativo: este rol no existe en el plugin y los modelos disponibles pueden variar.

El rol, en `agents/code-reviewer.md`:

```markdown
---
name: code-reviewer
description: Revisa un cambio y reporta errores.
model: sonnet
---

Revisa los archivos indicados. No los modifiques.
Entrega cada hallazgo con archivo, línea y explicación.
```

Una skill lo encarga:

```markdown
Encarga la revisión al rol `code-reviewer` según [Agent usage](../../knowledge/framework/agent-usage.md).
```

Su fila en la tabla de modelos:

```markdown
| Rol | Modelo | Esfuerzo |
| --- | --- | --- |
| `code-reviewer` | `gpt-5.6-terra` | medium |
```

Si el agente `codepso:code-reviewer` está disponible, se usa con el modelo de su cabecera (`sonnet`). Si no, se crea un subagente con el texto del rol y el modelo de la tabla.
