---
name: compass
description: >-
  Codepso Compass: Punto de entrada único: mostrar el estado de los changes (status), proponer el siguiente paso (next), empezar algo nuevo (new) o mostrar la ayuda (help).
  Usar solo al invocar la skill compass, o cuando se nombre Compass y se pida su estado, el siguiente paso o su ayuda.
  No usar por palabras sueltas como «estado» o «ayuda».
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Usar Compass con un solo comando

## Antes de empezar

Entradas: lo que el usuario escribió después de `compass`, que puede estar vacío.

No hace falta comprobar la configuración antes: lo hace el script, según [Activation](../../knowledge/framework/activation.md#la-skill-compass).

## Pasos

1. Ejecuta el comando siguiente. `<opción>` es la primera palabra que escribió el usuario, sin cambiarla por otra parecida; si no escribió nada, omítela.

   ```sh
   python3 <carpeta de esta skill>/scripts/compass.py --root <carpeta actual> <opción>
   ```

2. Muestra la respuesta completa y tal cual, sin resumirla, reordenarla ni agregar datos. No leas los changes por tu cuenta. Si la conversación no es en español, tradúcela sin cambiar los nombres, las rutas ni los comandos. Si el script falla, muestra su mensaje y detente.
3. Continúa según la opción:
   - **`next` con una lista de changes:** pregunta cuál. Ejecuta de nuevo el comando con `next <change>`, con el nombre tal como aparece en la lista. Si el usuario ya lo nombró al pedir `next`, úsalo directamente.
   - **`next` con una propuesta:** pregunta «¿Empezamos?» y espera la respuesta. Con un sí, sigue la skill que indica la línea `Skill:`, con ese change. Si no hay línea `Skill:`, no empieces nada.
   - **`new`:** si la respuesta es `Skill: …`, no la muestres: sigue [SDD start](../sdd-start/SKILL.md). Si el usuario escribió su idea después de `new`, úsala en su primer paso sin volver a pedirla.
   - **En los demás casos:** termina.

## Reglas

- No adivines. Con una frase libre, muestra las opciones y el catálogo, y no inicies ninguna skill.
- No cambies ningún archivo. Los cambios los hacen las skills a las que pasas.

## Al terminar

Entrega: la respuesta del script o el paso a la skill elegida.
Comprueba: que no empezó ningún paso de `next` sin la confirmación del usuario.
Informa: solo lo que respondió el script.

Por ejemplo, con `next` y un solo change abierto:

> Siguiente paso de `transferencias`: Propose · Tasks en la release 01 Cobrar por transferencia.
>
> Skill: `sdd-propose`
>
> ¿Empezamos?

## Recursos

- [compass.py](scripts/compass.py) — prepara todas las respuestas; ejecútalo en el paso 1.
