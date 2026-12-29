# Template

Usa este formato para redactar el `design.md` de una release con cambios de código. Omite las secciones que no tengan contenido. Cita las reglas `R#` de la especificación en vez de repetirlas.

```markdown
# Design

## Recorrido

<Pasos numerados de lo que ocurre, desde la acción del usuario hasta el resultado. Marca en negrita las piezas y termina indicando cuáles son nuevas y cuáles existentes.>

## Piezas nuevas

### <Nombre de la pieza>

- **Qué es:** <descripción en lenguaje sencillo.>
- **Para qué:** <qué requisitos cumple (R#).>
- **Dónde:** <ruta del archivo nuevo.>
- **Cómo funciona:** <Opcional. Pasos o reglas internas que no son evidentes.>

## Piezas existentes que se modifican

### <Nombre de la pieza>

- **Qué es:** <qué hace hoy, con su ruta.>
- **Cambio:** <qué se agrega o cambia y qué no.>
- **Por qué:** <Opcional. Motivo cuando no es evidente.>

## Piezas existentes que se reutilizan sin cambios

### <Nombre de la pieza>

- **Qué es:** <qué hace hoy, con su ruta.>
- **Cómo lo usa el change:** <cómo encaja en el recorrido (R#).>

## Preparación de datos

<Opcional. Datos, configuración o filas que hay que crear para que funcione, y por qué.>
```

En un workspace, si la línea `**Proyectos:**` del `index.md` de la release tiene más de un proyecto, agrupa las piezas en una sección por proyecto, con su clave, en el orden de esa línea. Dentro de cada una, las secciones de la plantilla bajan un nivel:

```markdown
## web

### Piezas nuevas

#### Opción de transferencia

## backend

### Piezas existentes que se modifican

#### Servicio de canje
```

El `Recorrido` y la `Preparación de datos` quedan al inicio, fuera de los grupos, porque cruzan los proyectos.
