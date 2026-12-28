# Changelog template

Usa este formato para el `changelog.md` de un change y para el `CHANGELOG.md` de la raíz. Sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/): lo más reciente arriba y solo las secciones con contenido, entre `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed` y `Security`.

## Change

Al cerrar cada release se agregan sus líneas a `Unreleased`:

```markdown
# Changelog

## Unreleased

### Added

- <Qué se agregó>.

### Fixed

- <Qué se corrigió>.
```

## CHANGELOG.md de la raíz

Al cerrar el change, sus líneas pasan al `CHANGELOG.md` de la raíz. [changelog.py](../../../skills/sdd-close/scripts/changelog.py) dice en qué sección:

| Proyecto | Sección | Ejemplo |
| --- | --- | --- |
| Usa versiones | La de lo no publicado, con el nombre que ya tenga. Al publicar, esas líneas pasan a la versión. | `## Unreleased` |
| No usa versiones | La de la fecha de cierre, que comparten los changes cerrados ese día. | `## 2026-12-15` |

Si el archivo ya existe, usa el idioma y los nombres de sus secciones, como `Añadido` en lugar de `Added`, y no cambies lo que ya estaba escrito. Compass no elige números de versión: eso es parte de publicar.

Si no existe, créalo así:

```markdown
# Changelog

## <Unreleased o AAAA-MM-DD>

### Added

- <Qué se agregó>.
```

`docs/knowledge/index.md` lo enlaza con esta línea:

```markdown
- [Changelog](../../CHANGELOG.md) — qué se entregó y cuándo.
```
