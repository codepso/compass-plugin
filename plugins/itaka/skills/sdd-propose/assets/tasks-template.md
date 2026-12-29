# Template

Usa este formato para crear `tasks.md`.

```markdown
# Tasks

Fuente: [Specification](specification.md)

## Front-end

<Opcional. Tareas de front-end, con este formato:>

- [ ] T-01 — <verbo y resultado>
  - Origen: <requisito o escenario>
  - Resultado: <comportamiento observable>
  - Verificación: <pasos y resultado esperado>
  - Depende de: <identificadores o ninguna>

## Backend

<Opcional. Tareas de backend, con el mismo formato.>

## Infraestructura

<Opcional. Tareas de infraestructura, con el mismo formato.>

## Decisiones pendientes

<Opcional. Cada duda que impide la ejecución, con su fuente insuficiente y su impacto.>
```

En un workspace, reemplaza Front-end, Backend e Infraestructura por una sección por proyecto de la línea `**Proyectos:**` del `index.md` de la release, con su clave y en ese orden. No uses otras claves. Los identificadores siguen una sola numeración en toda la release:

```markdown
## web

- [ ] T-01 — Mostrar la opción de transferencia
  - Origen: R1
  - Resultado: el member ve la opción si tiene al menos 2000 puntos.
  - Verificación: con 1999 puntos la opción no aparece.
  - Depende de: T-02

## backend

- [ ] T-02 — Registrar el canje por transferencia
  - Origen: R1
  - Resultado: el canje descuenta los puntos y queda pendiente de pago.
  - Verificación: una prueba crea el canje y comprueba el saldo.
  - Depende de: ninguna
```
