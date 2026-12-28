# Catalog template

Usa este formato para crear `docs/catalog.md` de un workspace. Lo crea y actualiza [catalog.py](../../../skills/okf-create/scripts/catalog.py): el bloque entre `BEGIN` y `END` se regenera siempre, y lo que está fuera se puede editar a mano. En Relaciones, el enlace a `architecture.md` aparece solo si ese archivo existe; mientras tanto dice `Pendiente`.

```markdown
# Catalog

<!-- BEGIN:codepso-compass:catalog -->
<!-- END:codepso-compass:catalog -->

## Relaciones

Cómo se conectan los proyectos: [Architecture](knowledge/architecture.md).
```

El script escribe dentro del bloque una sección por proyecto, con este formato:

```markdown
## <clave>

- **Repositorio:** <URL de workspace.yml>
- **Responsabilidad:** <celda de Componentes en docs/knowledge/architecture.md>
- **Features:** [<Feature>](knowledge/features/<feature>.md), …
- **Código:** [projects/<path>](../projects/<path>/)
```
