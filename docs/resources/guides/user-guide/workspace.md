# Trabajar con varios proyectos

Muchos productos tienen varios repositorios: la web, el backend, el panel de administración. Un **workspace** los reúne para planificar y documentar el producto en un solo lugar.

## Qué es un workspace

Es un repositorio propio, con los proyectos descargados dentro de su carpeta `projects/`. Cada proyecto sigue siendo su propio repositorio:

```text
recompensas-ws/          ← repositorio del workspace
├── .codepso/
│   ├── config.yaml
│   └── workspace.yml    ← la lista de proyectos
├── docs/
│   ├── catalog.md       ← qué hace cada proyecto
│   ├── knowledge/
│   └── changes/
└── projects/
    ├── web/             ← repositorio de la web
    ├── backend/         ← repositorio del backend
    └── admin/           ← repositorio del panel
```

Compass sabe que una carpeta es un workspace porque tiene `.codepso/workspace.yml`. Ese archivo lo crea Codepso CLI o una persona; Compass solo lo lee y lo comprueba. Su formato está en [Los archivos de configuración](configuration.md#workspaceyml).

Un workspace siempre usa git, igual que sus proyectos.

## Preparar el workspace

Se prepara igual que un proyecto: abre la carpeta del workspace y escribe `/codepso:setup`, como explica [Preparar un proyecto](setup.md). Además, `okf-create` crea `docs/catalog.md`, que lista cada proyecto con su repositorio, lo que hace y sus partes documentadas.

El catálogo lo genera Compass. No lo edites a mano: si un dato está mal, se corrige donde se origina, y Compass lo vuelve a generar.

## Planificar un trabajo que toca varios proyectos

Un change que toca varios proyectos se crea y se planifica desde la carpeta del workspace. Sus documentos se guardan en el `docs/changes/` del workspace, y la documentación final, en su `docs/knowledge/`.

Las phases son las mismas que en un [trabajo grande](full-change.md) o un [trabajo sencillo](quick-change.md). La diferencia está al programar: cada parte se programa y se guarda en el repositorio del proyecto que toca. Antes de cada fase, Compass comprueba que cada proyecto de la release esté listo y te dice cuál no lo está.

## Pasar la documentación de un proyecto al workspace

Si un proyecto ya usaba Compass antes de tener workspace, su documentación está en su propio `docs/knowledge/`. **Migrarlo** la pasa al workspace, para que cada parte del producto se lea completa en un solo lugar.

Desde la carpeta del workspace, escribe `/codepso:workspace-migrate`. Compass muestra el estado de cada proyecto:

| Estado | Qué significa | Qué hacer |
| --- | --- | --- |
| `No clonado` | El proyecto no está descargado en `projects/` | Descargarlo |
| `Sin Compass` | El proyecto no tiene Compass configurado | Configurarlo con `/codepso:setup` |
| `Sin migrar` | Tiene Compass y su documentación sigue en el proyecto | Se puede migrar |
| `Migrado` | Su documentación ya está en el workspace | Nada |

Compass te propone dónde va cada documento y, con tu aprobación, lo escribe en el workspace. En el proyecto solo queda un enlace al workspace. La migración no se puede deshacer, y un proyecto con changes abiertos no se migra hasta cerrarlos.

Al migrar, Compass también te propone la lista **`shared`**: los archivos del proyecto que, si cambian, pueden afectar a otros proyectos, como las rutas de la API o las migraciones de la base de datos.

## Trabajar dentro de un proyecto migrado

Un proyecto migrado se trabaja desde el workspace. La única excepción es un change que toca solo ese proyecto:

1. Al crear el change en el proyecto, Compass pregunta: «¿El change toca solo este proyecto?».
2. Si dices que no, Compass te indica que lo crees desde el workspace.
3. Si dices que sí, el change se crea y queda anotado quién lo autorizó y cuándo.

Mientras programas, Compass revisa si cambiaste algún archivo de la lista `shared`. Si lo hiciste, se detiene y te pide continuar desde el workspace, porque ese cambio puede afectar a otros proyectos.

Al cerrar ese change, el código queda terminado, pero su documentación queda pendiente para el workspace.

## Poner al día el workspace

Desde la carpeta del workspace, escribe `/codepso:workspace-sync`. Compass vuelve a generar el catálogo y te muestra los changes de los proyectos migrados que esperan pasar su documentación al workspace. Para cada uno te propone qué escribir y, con tu aprobación, lo pasa.
