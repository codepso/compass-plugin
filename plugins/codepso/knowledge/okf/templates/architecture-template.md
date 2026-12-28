# Architecture template

Usa este formato para crear `docs/knowledge/architecture.md`. Las decisiones técnicas no tienen sección propia: cada una va en la sección que le corresponde, con su motivo. Omite las secciones sin contenido.

````markdown
# Architecture

## Componentes

| Componente | Responsabilidad | Tecnología |
| --- | --- | --- |
| <Componente> | <qué hace> | <lenguaje, framework o base de datos> |

## Comunicación

```text
<Diagrama de cómo se conectan los componentes>
```

- **<Aspecto>:** <cómo se comunican y por qué>.

## Integraciones

| Servicio | Para qué | Componente |
| --- | --- | --- |
| <Servicio de terceros> | <para qué se usa> | <qué componente lo usa> |

El detalle está en [Integrations](integrations.md).

## Datos

- **<Base o almacén>:** <qué guarda y por qué está separado así>.

## Seguridad

- **<Aspecto>:** <cómo se protege>.

## Infraestructura

| Entorno | Estado | Dónde está |
| --- | --- | --- |
| <Entorno> | <En uso o Propuesta> | <servicios donde se ejecuta> |
````
