# Close change

Documenta lo vigente del change en el `docs/knowledge/` del mismo ámbito que el change, en el idioma `default` del proyecto según [Language](../../../knowledge/framework/language.md#idioma-del-proyecto), organizado según [Knowledge](../../../knowledge/okf/directory-structure/base.md#knowledge) y redactado según [Conocimiento vigente](../../../knowledge/okf/rules.md#conocimiento-vigente), y elimina su carpeta. El [`CHANGELOG.md`](../../../knowledge/okf/directory-structure/base.md#changelog) de la raíz conserva lo que entregó el change.

## Antes de empezar

Comprueba en la tabla del `overview.md` que todas las releases tengan `Release Status` = `Terminado`. Si alguna sigue abierta, detente e indica cuál y que primero se cierre con [Close release](close-release.md).

Lee `.itaka/config.yaml`. Con `knowledge.layout: own`, aplica [Organización propia](../../../knowledge/okf/directory-structure/base.md#organización-propia): en los pasos 2, 3, 7 y 9, propón qué documento existente de `docs/knowledge/` actualizar en lugar de crear features, y no ejecutes `check_knowledge.py`.

En un [workspace](../../../knowledge/okf/directory-structure/workspace.md), es decir, si existe `.itaka/workspace.yml`, el ámbito es el workspace: todo el knowledge del change va a su `docs/knowledge/`, con un solo commit en su repositorio, y los proyectos de `projects/` no reciben documentación. En el paso 3, la línea `**Proyectos:**` de cada feature reúne los proyectos de la tabla «Proyectos afectados» del `discover.md` que participan en ella, junto con los que ya tenía.

Si el `overview.md` del change tiene la línea `**Workspace:**`, es un change autorizado en un [proyecto migrado](../../../knowledge/okf/directory-structure/workspace.md#trabajar-en-un-proyecto-migrado), y su knowledge lo pasa después [Workspace sync](../../workspace-sync/SKILL.md). No sigas los pasos siguientes:

1. Comprueba los archivos compartidos con el comando siguiente. Si falla, muestra su mensaje y detente: el change debe continuar desde el workspace.

   ```sh
   python3 <carpeta de sdd-apply>/scripts/check_shared.py --root <proyecto> --change <change>
   ```

2. No escribas nada en `docs/knowledge/` y conserva la carpeta del change tal como está.
3. En el `overview.md`, cambia `**Stage:**` a `Close change` y `**Stage Status:**` a `Pendiente de workspace`, y haz el commit de planificación.

## Pasos

1. Lee los `AGENTS.md` aplicables, el `overview.md`, el `discover.md`, el `specification.md`, el `design.md`, el `debt.md` y el `changelog.md` del change, sus carpetas `research/` y `resources/`, y el `docs/knowledge/` del mismo ámbito.
2. Identifica las features que el change crea o modifica. Una feature es algo que una persona u otro sistema puede hacer con el producto, o que el producto hace por ellos, como enviar una consulta o vencer los puntos. La identidad visual, los textos, la configuración y la preparación de un entorno no son features, aunque se vean en el producto o den nombre al change.
   - Busca primero una feature existente donde encaje lo entregado. Si no hay ninguna y lo entregado cumple la definición, propón una nueva, con su nombre según [Nombre de la carpeta](../../../knowledge/framework/rules.md#nombre-de-la-carpeta), y di qué permite hacer.
   - Si lo entregado no cumple la definición, no crees ninguna. Actualiza una existente solo si cambió algo que ella describe. Si queda algo que convenga conservar, como los usos del logo, propón guardarlo en una guía de `docs/resources/guides/`.
3. Prepara cada feature con su [plantilla](../../../knowledge/okf/templates/feature-template.md). Si existe, fusiona las funcionalidades, las reglas y la implementación del change con las vigentes, reescribe las que cambian y quita las que ya no aplican. Describe el estado actual, sin historia.
4. Si el change cambia los roles, los servicios de terceros o la arquitectura, prepara `roles.md`, `integrations.md` o `architecture.md` con sus plantillas: [Roles](../../../knowledge/okf/templates/roles-template.md), [Integrations](../../../knowledge/okf/templates/integrations-template.md) y [Architecture](../../../knowledge/okf/templates/architecture-template.md). El detalle de construcción que el código ya muestra no pasa a `knowledge/`.
5. Clasifica la deuda como pendiente o resuelta. Una entrada del `debt.md` del change está resuelta si una release posterior a su origen ya la cubrió. Una entrada de `knowledge/debt.md` está resuelta si el change la cubrió. Si no está claro, considérala pendiente y pregunta en la propuesta.
6. Lleva la deuda pendiente a `knowledge/debt.md`, en la sección de su feature, según su [plantilla](../../../knowledge/okf/templates/debt-template.md); la que no pertenece a una feature va en `Sistema`. Quita la deuda resuelta y las secciones que queden vacías.
7. Si se creó una feature o cambió su propósito, actualiza `overview.md` con su [plantilla](../../../knowledge/okf/templates/overview-template.md).
8. Lleva las líneas de la sección `Unreleased` del `changelog.md` del change al `CHANGELOG.md` de la raíz del mismo ámbito, según su [plantilla](../../../knowledge/okf/templates/changelog-template.md#changelogmd-de-la-raíz). Este comando dice en qué sección; no elijas otra:

   ```sh
   python3 <carpeta de esta skill>/scripts/changelog.py --root <proyecto o workspace>
   ```

   Copia las líneas sin cambiar su significado, traducidas si el idioma cambia.
9. Enlaza desde `knowledge/index.md` cada documento nuevo, incluida cada feature, y, si falta, el `CHANGELOG.md` de la raíz con la línea de su [plantilla](../../../knowledge/okf/templates/changelog-template.md#changelogmd-de-la-raíz).
10. Propón qué documentos de `research/` y `resources/` del change siguen siendo útiles para moverlos a `docs/research/` y `docs/resources/` del mismo ámbito. Los documentos movidos se traducen al idioma `default` si el idioma cambia. Lo que no se mueva se elimina con el change.
11. Prepara la eliminación de la carpeta del change: reemplaza los enlaces a ella desde otros documentos por enlaces a `knowledge/` o por su nombre sin enlace. Su fila del [historial de changes](../../sdd-start/references/anatomy.md#historial-de-changes) y su línea de `docs/changes/index.md` las cambia el script del paso 13.
12. Presenta los cambios por archivo, con su origen en la planificación, dónde va cada feature, la deuda marcada como `Pendiente` o `Resuelta`, los documentos que se moverán y la ruta de la carpeta que se eliminará. Aclara que lo que no se pasó a `knowledge/` ni se movió se elimina. Espera la aprobación explícita.
13. Antes de aplicar, vuelve a leer los documentos de `knowledge/` y el `CHANGELOG.md` que vas a cambiar, y repite el comando del paso 8, porque la fecha puede ser otra. Si cambiaron desde que preparaste la propuesta, actualízala y preséntala de nuevo. Después, aplica los cambios aprobados, mueve los documentos aprobados, cierra la fila del change con el comando siguiente y elimina la carpeta del change:

    ```sh
    python3 <carpeta de sdd-start>/scripts/history.py --root <proyecto> close <change>
    ```

## Al terminar

Comprueba el formato de las features con el comando siguiente y corrige lo que indique:

```sh
python3 <carpeta de esta skill>/scripts/check_knowledge.py --root <proyecto>
```

En un workspace, regenera después el catálogo y revisa que cada feature aparezca en sus proyectos:

```sh
python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace>
```

Comprueba también que los índices de `knowledge/`, `docs/research/` y `docs/resources/` lleguen a cada documento y que ningún enlace apunte a la carpeta eliminada.

Por ejemplo, al cerrar el change `pagos-en-linea`:

```text
CHANGELOG.md                              # añade lo que entregó el change
docs/
├── knowledge/
│   ├── index.md                          # enlaza la feature Pagos
│   ├── overview.md                       # añade la feature Pagos
│   ├── integrations.md                   # añade la pasarela de pagos
│   ├── debt.md                           # en Pagos: el reintento automático pendiente
│   └── features/
│       └── pagos.md                      # funcionalidades, reglas e implementación de los pagos
└── research/
    └── pasarelas-de-pago.md              # comparación de proveedores, útil para otros changes
```

Después, la carpeta `docs/changes/pagos-en-linea/` ya no existe.
