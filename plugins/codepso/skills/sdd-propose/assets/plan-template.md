# Template

Usa este formato para completar el `plan.md` de un quick-change.

```markdown
# Plan

## Debe cumplir

- **P1** — <Comportamiento que se puede comprobar.>
- **P2** — <Otro comportamiento.>

## Decisiones técnicas

<Opcional. Cada decisión y su motivo, en una línea.>

## Reglas

1. **No afecta a otros:** <Cumple o No cumple, y en qué te basas.>
2. **Es pequeño:** <Cumple o No cumple, y en qué te basas.>
3. **Está claro:** <Cumple o No cumple, y en qué te basas.>
4. **No es delicado:** <Cumple o No cumple, y en qué te basas.>

## Tareas

- [ ] T-01 — <verbo y resultado> (P1)
  - Comprobación: <pasos y resultado esperado>
```

En un workspace, agrega la línea `**Proyectos:**` debajo del título, con las claves de `.codepso/workspace.yml`, y una sección por proyecto dentro de `Tareas`, en ese orden. La numeración es una sola. Pon primero el proyecto del que depende el otro:

```markdown
# Plan

**Proyectos:** backend, web

## Debe cumplir

- **P1** — El endpoint del perfil devuelve el apellido.
- **P2** — La ventana del perfil muestra el apellido.

## Reglas

1. **No afecta a otros:** Cumple. El endpoint agrega un campo y conserva los demás.
2. **Es pequeño:** Cumple. Son 2 tareas.
3. **Está claro:** Cumple. No hay decisiones pendientes.
4. **No es delicado:** Cumple. La columna `last_name` ya existe y solo se lee.

## Tareas

### backend

- [ ] T-01 — Devolver el apellido en el endpoint del perfil (P1)
  - Comprobación: la prueba del endpoint recibe `last_name`.

### web

- [ ] T-02 — Mostrar el apellido en la ventana del perfil (P2)
  - Comprobación: la ventana muestra «Pérez» para Ana Pérez.
```
