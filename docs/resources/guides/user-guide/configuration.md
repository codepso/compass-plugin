# Los archivos de configuración

Compass usa dos archivos, los dos dentro de la carpeta `.codepso/` de la raíz del repositorio:

- **`config.yaml`:** activa Compass. Todo proyecto y todo workspace lo tienen.
- **`workspace.yml`:** la lista de proyectos. Solo lo tiene un workspace.

Si un archivo tiene un error, Compass se detiene y dice qué corregir. Por ejemplo: `Error: .codepso/config.yaml: schema_version debe ser 1`.

## config.yaml

Lo crea `/codepso:setup`. Puedes editarlo a mano después.

```yaml
schema_version: 1
language:
  default: es
  changes: en
knowledge:
  layout: own
```

| Campo | Obligatorio | Qué hace |
| --- | --- | --- |
| `schema_version` | Sí | La versión del formato. Siempre es `1`. |
| `language.default` | Sí, si hay `language` | El idioma en que Compass escribe, como código: `es`, `en` o `pt-BR`. `setup` siempre lo escribe. |
| `language.changes` | No | Otro idioma solo para `docs/changes/`. Sin este campo, los changes usan `default`. |
| `knowledge.layout` | No | Con `own`, Compass conserva la organización que ya tenía `docs/knowledge/` y actualiza esos documentos en lugar de crear otros. `setup` lo propone si la encuentra. |
| `workspace` | No | Solo en un proyecto que pertenece a un workspace. Se explica abajo. |

No se admiten otros campos.

### La sección workspace

Un proyecto que pertenece a un workspace lo indica así. Esta sección la escribe `/codepso:workspace-migrate` al migrar el proyecto.

```yaml
schema_version: 1
language:
  default: es
workspace:
  id: recompensas-ws
  repository: https://github.com/<organización>/recompensas-ws.git
  migrated: true
  shared:
    - app/routes/**
    - migrations/**
```

| Campo | Obligatorio | Qué hace |
| --- | --- | --- |
| `id` | Sí | El identificador del workspace. |
| `repository` | Sí | La dirección del repositorio del workspace. |
| `migrated` | Sí | `true` si la documentación del proyecto ya pasó al workspace; si no, `false`. |
| `shared` | No | Los archivos que, si cambian, pueden afectar a otros proyectos. Se escriben como en `.gitignore`: `app/routes/**` cubre todo lo que hay dentro de esa carpeta. |

## workspace.yml

Lista los proyectos de un workspace. Compass no lo crea ni lo corrige: lo crea Codepso CLI o una persona. Compass solo lo lee y lo comprueba.

```yaml
schema_version: 1

workspace:
  id: recompensas-ws
  name: Recompensas
  repository: https://github.com/<organización>/recompensas-ws.git

repositories:
  web:
    repository: https://github.com/<organización>/web.git
    path: web
  backend:
    repository: https://github.com/<organización>/backend.git
    path: backend
```

| Campo | Qué hace |
| --- | --- |
| `schema_version` | La versión del formato. Siempre es `1`. |
| `workspace` | El identificador, el nombre y el repositorio del workspace. Los tres son obligatorios. |
| `repositories` | Un proyecto por clave, como `backend`. La clave es el nombre del proyecto en toda la documentación. |
| `repository` | La dirección del repositorio del proyecto. |
| `path` | La carpeta del proyecto dentro de `projects/`: `path: backend` es `projects/backend/`. |

Compass comprueba que:

- Dos proyectos no tengan la misma clave ni el mismo `path`.
- Cada `path` quede dentro de `projects/`: no puede empezar con `/` ni contener `..`.

Compass ignora las demás secciones del archivo, que pueden ser de Codepso CLI.
