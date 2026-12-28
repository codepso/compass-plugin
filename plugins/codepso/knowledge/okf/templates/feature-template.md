# Feature template

Usa este formato para crear `docs/knowledge/features/<feature>.md`.

- `Funcionalidades` se agrupa por el lugar desde donde se usa, con los mismos nombres en todas las features, como Web, App o Control Panel.
- `Reglas` es una sola lista, sin grupos. Una regla por línea, con datos concretos, como «al menos 1000 puntos», y sin pantallas ni código.
- `Ejemplos` solo existe si algún ejemplo muestra un cálculo o qué pasa justo en un límite. Un ejemplo que repite la regla no se escribe.
- Una feature no dice qué rol puede hacer cada cosa: eso va en `roles.md`.
- **Solo en un workspace:** la línea `**Proyectos:**` va debajo de la descripción, con las claves de `.codepso/workspace.yml`, y `Implementación` se agrupa por proyecto con esas mismas claves. En un proyecto sin workspace, ninguna de las dos cosas existe.

```markdown
# <Feature>

<Para qué sirve, en una línea.>

## Funcionalidades

**<Lugar, como Web o Control Panel>**
- <Acción que se puede hacer>

## Reglas

- <Regla>

## Ejemplos

| Situación | Resultado |
| --- | --- |
| <Caso concreto> | <Qué debe pasar> |

## Implementación

- **<Aspecto>:** <cómo está hecho y por qué>.
```

En un workspace, la línea `Proyectos` y la `Implementación` quedan así:

```markdown
# <Feature>

<Para qué sirve, en una línea.>

**Proyectos:** <clave>, <clave>

…

## Implementación

**<clave>**
- **<Aspecto>:** <cómo está hecho en ese proyecto y por qué>.

**<clave>**
- **<Aspecto>:** <cómo está hecho en ese proyecto y por qué>.
```
