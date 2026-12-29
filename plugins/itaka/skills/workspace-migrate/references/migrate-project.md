# Migrate project

Procedimiento para pasar al workspace el knowledge de un proyecto `Sin migrar`, después de que `migrate.py check` lo aprobó.

## Pasos

1. Lee todo el `docs/knowledge/` del proyecto, con `features/` o con su organización propia (`knowledge.layout: own`). Lee también el `docs/knowledge/` y el `docs/catalog.md` del workspace.
2. Prepara la propuesta. Cada documento del proyecto va a un lugar del workspace:
   - **Lo que hace el producto:** a una feature de `docs/knowledge/features/`, con su [plantilla](../../../knowledge/okf/templates/feature-template.md). Busca primero una feature existente donde encaje; si la hay, fusiona sus funcionalidades y reglas, y agrega el proyecto a su línea `**Proyectos:**`. Si no la hay, crea una con `**Proyectos:** <clave>`. Lo técnico del proyecto va al grupo `**<clave>**` de su `Implementación`.
   - **Roles, integraciones, arquitectura y deuda:** se fusionan con `roles.md`, `integrations.md`, `architecture.md` y `debt.md` del workspace, con sus [plantillas](../../../knowledge/okf/templates/index.md). La responsabilidad del proyecto va a la tabla `Componentes` de `architecture.md`, con su clave en la primera columna, para que el catálogo la muestre.
   - **Changelog:** el `CHANGELOG.md` de la raíz del proyecto se queda donde está.
   - **Lo que no es knowledge,** como guías de instalación o referencias técnicas, no se migra: sigue en el proyecto, fuera de `docs/knowledge/`.
3. Propón la lista `shared`: patrones, como los de `.gitignore`, de los archivos del proyecto que usan otros proyectos, como las rutas de la API, las migraciones de una base de datos compartida o un contrato. Puede quedar vacía.
4. Presenta, en una sola propuesta: dónde va cada documento del proyecto, qué feature se crea o se fusiona, la lista `shared` y este aviso: «La migración es irreversible: el knowledge del proyecto se borra y solo queda en el workspace». Espera la aprobación explícita.
5. Escribe lo aprobado en el workspace y enlaza cada feature nueva desde `docs/knowledge/index.md`. Comprueba las features y regenera el catálogo; corrige lo que indiquen:

   ```sh
   python3 <carpeta de sdd-close>/scripts/check_knowledge.py --root <workspace>
   python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace>
   ```

6. Haz el commit del workspace con todo lo escrito: `docs(knowledge): migrate <clave>`. `migrate.py finish` no continúa si el workspace tiene cambios sin commit.

## Ejemplo

`backend` tiene `docs/knowledge/features/puntos.md` con la regla «El canje por PayPal requiere al menos 1000 puntos», y el workspace ya tiene `features/puntos.md` de `web`. La propuesta fusiona la regla en esa feature, cambia su línea a `**Proyectos:** web, backend` y agrega el grupo `**backend**` a su `Implementación`. El catálogo muestra Puntos en web y backend.
