# Overview template

Usa este formato para crear `docs/knowledge/overview.md`. Es un resumen: cada sección tiene pocas líneas y enlaza a su documento completo. `Usuarios` nombra todos los roles, sin agruparlos. Mientras no haya contenido, cada sección dice `Pendiente.`

```markdown
# Overview

## Objetivo

<Qué es el producto y para qué sirve, en dos o tres líneas.>

## Usuarios

- **<Rol>:** <qué hace en el producto>.

Los permisos completos están en [Roles](roles.md).

## Funcionalidades

- [<Feature>](features/<feature>.md): <qué permite hacer>.

## Arquitectura

<Qué piezas lo forman.> [Ver arquitectura](architecture.md)

## Integraciones

<Qué servicios de terceros usa y para qué.> [Ver integraciones](integrations.md)
```
