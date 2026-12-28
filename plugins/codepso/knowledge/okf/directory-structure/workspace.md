# Workspace

Un workspace reúne los repositorios de un mismo producto, como la web, el backend y el admin, en un repositorio propio. Los proyectos se descargan dentro de su carpeta `projects/`.

## Cómo lo reconoce Compass

Una carpeta es un workspace solo si tiene `.codepso/workspace.yml`. No hay otra señal: sin ese archivo, Compass la trata como un proyecto normal y nunca crea el catálogo.

El workspace también es un proyecto de Compass. Tiene su `.codepso/config.yaml`, su `docs/knowledge/` y su `docs/changes/`, y usa las mismas skills que cualquier proyecto.

```text
recompensas-ws/
├── .codepso/
│   ├── config.yaml
│   └── workspace.yml
├── docs/
│   ├── index.md
│   ├── catalog.md
│   └── knowledge/
│       ├── architecture.md
│       └── features/
│           ├── members.md
│           └── puntos.md
└── projects/
    ├── web/
    ├── backend/
    └── admin/
```

## workspace.yml

Lista los proyectos del workspace. **Compass no lo crea ni lo corrige**: lo crea Codepso CLI o el usuario. Compass solo lo lee y lo comprueba.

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
  admin:
    repository: https://github.com/<organización>/admin.git
    path: admin
```

- **`workspace`:** el identificador, el nombre y el repositorio del workspace. Los tres son obligatorios.
- **`repositories`:** un proyecto por clave, como `backend`. La clave es el nombre del proyecto en todo Compass: en el catálogo, en la línea `Proyectos` de las features y en `architecture.md`.
- **`path`:** la carpeta del proyecto dentro de `projects/`. `path: backend` es `projects/backend/`.

Reglas que se comprueban:

- Dos proyectos no pueden tener la misma clave ni el mismo `path`.
- Cada `path` queda dentro de `projects/`: no puede empezar con `/` ni contener `..`.
- Compass lee solo `schema_version`, `workspace` y `repositories`. Ignora las demás secciones, que pueden ser de Codepso CLI.

[Setup](../../../skills/setup/SKILL.md) lo comprueba al configurar Compass, y [OKF create](../../../skills/okf-create/SKILL.md), antes de escribir. Si tiene errores, se detienen sin escribir nada y dicen qué corregir. Por ejemplo:

```text
Error: .codepso/workspace.yml: web y admin usan el mismo path: web
```

## La sección workspace de un proyecto

El `.codepso/config.yaml` de un proyecto que pertenece a un workspace lo indica con la sección `workspace`:

```yaml
schema_version: 1
language:
  default: es
workspace:
  id: recompensas-ws
  repository: https://github.com/<organización>/recompensas-ws.git
  migrated: false
  shared:
    - app/routes/**
    - migrations/**
```

- **`id` y `repository`:** los del workspace al que pertenece.
- **`migrated`:** `true` si su conocimiento ya pasó al workspace, `false` si todavía está en el proyecto.
- **`shared`:** opcional. Los archivos del proyecto que, si cambian, pueden afectar a otros proyectos, como las rutas de la API o las migraciones de una base de datos compartida. Usa patrones como los de `.gitignore`.

Setup comprueba la sección, pero no la escribe: la escribe la [migración](#migrar-un-proyecto).

## Catálogo

`docs/catalog.md` dice qué proyectos forman el workspace y qué features tiene cada uno. Lo genera el script [catalog.py](../../../skills/okf-create/scripts/catalog.py) con la [plantilla](../templates/catalog-template.md), nunca el agente a mano.

```markdown
# Catalog

<!-- BEGIN:codepso-compass:catalog -->
## web

- **Repositorio:** https://github.com/<organización>/web.git
- **Responsabilidad:** Sitio donde los members ven y canjean sus puntos.
- **Features:** [Puntos](knowledge/features/puntos.md)
- **Código:** [projects/web](../projects/web/)

## backend

- **Repositorio:** https://github.com/<organización>/backend.git
- **Responsabilidad:** Guarda los datos y procesa los canjes.
- **Features:** [Members](knowledge/features/members.md), [Puntos](knowledge/features/puntos.md)
- **Código:** [projects/backend](../projects/backend/)

## admin

- **Repositorio:** https://github.com/<organización>/admin.git
- **Responsabilidad:** Pendiente
- **Features:** Pendiente
- **Código:** [projects/admin](../projects/admin/)
<!-- END:codepso-compass:catalog -->

## Relaciones

Cómo se conectan los proyectos: [Architecture](knowledge/architecture.md).
```

### De dónde sale cada dato

| Dato | Fuente | Si no hay dato |
| --- | --- | --- |
| Proyectos y su orden | `.codepso/workspace.yml` | Siempre existe |
| Repositorio | El `repository` del proyecto en `workspace.yml` | Siempre existe |
| Responsabilidad | La fila de la tabla `Componentes` de `docs/knowledge/architecture.md` cuya primera columna es la clave del proyecto | `Pendiente` |
| Features | Las features de `docs/knowledge/features/` cuya línea `Proyectos` nombra al proyecto, ordenadas por título | `Pendiente` |
| Código | El `path` del proyecto | Siempre existe |
| Enlace de Relaciones | `docs/knowledge/architecture.md`, si existe | `Pendiente` |

El script nunca lee `projects/`. Por eso el catálogo sale igual en cualquier computadora, tenga o no los proyectos descargados. Si un proyecto no está descargado, el enlace a su código no abre.

### Qué se puede editar

- **Dentro del bloque** entre `BEGIN` y `END`: nada. El script lo reescribe cada vez. Para cambiar un dato, se cambia su fuente.
- **Fuera del bloque**, como la sección Relaciones: se edita a mano. El script solo cambia ahí el enlace a `architecture.md`: lo pone cuando el archivo existe y, si falta, escribe `Pendiente`.

Si una feature nombra un proyecto que no está en `workspace.yml`, el script no escribe nada y dice qué corregir:

```text
Error: docs/knowledge/features/puntos.md nombra el proyecto «mobile», que no está en .codepso/workspace.yml
```

### Quién crea y actualiza el catálogo

| Cuándo | Quién ejecuta catalog.py |
| --- | --- |
| Al preparar la documentación del workspace | [OKF create](../../../skills/okf-create/SKILL.md), que además enlaza el catálogo desde `docs/index.md` |
| Al cerrar un change que cambia features o `architecture.md` | [SDD close](../../../skills/sdd-close/references/close-change.md) |
| Al migrar un proyecto al workspace | [Workspace migrate](../../../skills/workspace-migrate/SKILL.md) |
| Cuando se quiera poner al día | [Workspace sync](../../../skills/workspace-sync/SKILL.md) |

En un proyecto sin `workspace.yml`, ninguna lo ejecuta.

## Features de un workspace

Una feature de un workspace tiene, además del formato de la [plantilla](../templates/feature-template.md):

- **La línea `Proyectos`** debajo de la descripción, con las claves de `workspace.yml` de los proyectos que participan.
- **La Implementación agrupada por proyecto**, con esas mismas claves.

```markdown
# Puntos

Permite a los members cobrar los puntos que ganaron.

**Proyectos:** web, backend

## Funcionalidades

**Web**
- Canjear puntos por PayPal

## Reglas

- El canje por PayPal requiere al menos 1000 puntos.

## Implementación

**backend**
- **Canje:** se valida el saldo antes de descontar los puntos, para no dejar saldos negativos.

**web**
- **Saldo:** se vuelve a pedir después de cada canje, para mostrar siempre el valor real.
```

`check_knowledge.py`, de `sdd-close`, comprueba la línea `Proyectos` y los grupos de Implementación. Los proyectos que no existen los detecta catalog.py.

## Migrar un proyecto

Un proyecto que ya usa Compass guarda su knowledge en su propio `docs/knowledge/`. Migrarlo lo pasa al workspace, para que cada feature se lea completa en un solo lugar. El proyecto conserva su código, su `README.md`, sus guías y sus referencias técnicas. La migración es irreversible.

Lo hace [Workspace migrate](../../../skills/workspace-migrate/SKILL.md), desde la carpeta del workspace. Primero muestra el estado de cada proyecto:

```text
web      Sin Compass
backend  Sin migrar
admin    No clonado
Se puede migrar: backend
```

| Estado | Qué significa | Qué hacer |
| --- | --- | --- |
| `No clonado` | No existe `projects/<path>/` | Clonarlo |
| `Sin Compass` | El proyecto no tiene `.codepso/config.yaml` | Configurarlo con [Setup](../../../skills/setup/SKILL.md) |
| `Sin migrar` | Tiene Compass, pero no `migrated: true` | Se puede migrar |
| `Migrado` | Su knowledge ya está en el workspace | Nada |

Un proyecto con changes abiertos no se migra:

```text
Error: `backend` tiene changes abiertos: `exportar-members`. Ciérralos antes de migrar
```

Los pasos son:

1. El agente propone dónde va cada documento del proyecto: lo que hace el producto, a una feature del workspace, nueva o existente, con el proyecto en su línea `Proyectos` y lo técnico en su grupo de `Implementación`; roles, integraciones, arquitectura y deuda, a los documentos del workspace. El `CHANGELOG.md` se queda en el proyecto. También propone la lista `shared`.
2. Con la aprobación, escribe todo en el workspace, regenera el catálogo y hace el commit del workspace.
3. Solo después, en el proyecto, borra su `docs/knowledge/` salvo `index.md`, deja en él el enlace al workspace y escribe la sección `workspace` de su `config.yaml` con `migrated: true` y `shared`. Hace el commit del proyecto. Si el workspace tiene cambios sin commit o sus features no pasan la comprobación, el proyecto no cambia.

Por ejemplo, backend tenía su propio `features/puntos.md` y el workspace ya tenía `features/puntos.md` de web. Al migrar, queda una sola feature Puntos con `**Proyectos:** web, backend` y los grupos `**web**` y `**backend**` en su `Implementación`. En backend solo queda:

```markdown
# Knowledge

El knowledge de este proyecto está en el workspace [recompensas-ws](https://github.com/<organización>/recompensas-ws.git).
```

El texto sale de su [plantilla](../templates/migrated-index-template.md). Si se vuelve a ejecutar [OKF create](../../../skills/okf-create/SKILL.md) en el proyecto, solo crea ese `index.md`.

## Trabajar en un proyecto migrado

Un proyecto migrado se trabaja desde el workspace, porque ahí está su knowledge. La única excepción es un change que toca solo ese proyecto y que el usuario autoriza hacer ahí.

### Crear el change

Al crear un change en un proyecto migrado, [SDD start](../../../skills/sdd-start/SKILL.md) pregunta: «Este proyecto está migrado al workspace `recompensas-ws`. ¿El change toca solo este proyecto?».

- **No:** el change no se crea, y Compass indica dónde hacerlo: «Crea el change desde el workspace `recompensas-ws`: `https://github.com/<organización>/recompensas-ws.git`».
- **Sí:** el change se crea con una línea fija en su `overview.md`, debajo de `Stage Status`, con el nombre de `git config user.name` y la fecha:

  ```markdown
  **Stage:** Discover

  **Stage Status:** En progreso

  **Workspace:** no requerido, autorizado por Ana Pérez el 2026-12-09
  ```

Solo los changes autorizados tienen esta línea. En un workspace o en un proyecto sin migrar, no se pregunta nada.

### Comprobar la lista `shared`

Lo que decide si el change toca otros proyectos no es el agente, sino la lista `shared` del `config.yaml` del proyecto. Antes del commit de cada tarea y al cerrar el change, `check_shared.py`, de [Implement](../../../skills/sdd-apply/references/implement.md), compara con esa lista los archivos que cambiaron desde que se autorizó el change, con commit o sin él. Si uno coincide, el change se detiene:

```text
Modificaste `app/routes/members.py`, que usan otros proyectos. Continúa desde el workspace
```

Los patrones siguen las reglas de `.gitignore`: `app/routes/**` cubre todo lo que está dentro de esa carpeta. Si a la lista le falta un archivo compartido, el script no lo detecta; se corrige editando la lista.

### Cerrar el change

Al cerrar el change, el código queda terminado, pero su knowledge no se escribe en el proyecto. [Close change](../../../skills/sdd-close/references/close-change.md) deja el overview en `**Stage:** Close change` y `**Stage Status:** Pendiente de workspace`, y conserva la carpeta del change, que es la fuente de lo que pasará al workspace.

### Ponerlo al día en el workspace

Desde el workspace, [Workspace sync](../../../skills/workspace-sync/SKILL.md) regenera el catálogo y muestra los changes pendientes de cada proyecto migrado:

```text
backend   exportar-members   Pendiente de workspace   2026-12-09
web       —                  sin pendientes
admin     —                  No clonado
Catálogo actualizado.
```

Para cada change pendiente, el agente propone qué pasa al workspace, igual que al cerrar un change en él: por ejemplo, `exportar-members` actualiza la feature Members, con `backend` en su línea `Proyectos`. Con la aprobación, hace primero el commit del workspace y después borra el change del proyecto, con su propio commit. Si el usuario no lo aprueba, el change sigue pendiente, con el motivo debajo de la línea `Workspace`:

```markdown
**Workspace:** no requerido, autorizado por Ana Pérez el 2026-12-09

**Motivo:** Falta la aprobación de Finanzas
```

## Un change en un workspace

Un change de un workspace se crea en su `docs/changes/` y recorre los mismos stages que en cualquier proyecto. Lo que cambia es que cada stage sabe qué proyectos toca. Por ejemplo, el change `transferencias` de `recompensas-ws` permite cobrar los puntos por transferencia bancaria y toca web, backend y admin.

| Stage | Qué cambia en un workspace | Ejemplo |
| --- | --- | --- |
| Discover | Los proyectos se proponen desde `docs/catalog.md`, y la primera columna de «Proyectos afectados» usa sus claves de `workspace.yml`. [Start planning](../../../skills/sdd-start/references/start-planning.md) | Filas `web`, `backend` y `admin` |
| Releases | Cada release declara sus proyectos con la línea `**Proyectos:**` de su `index.md`. [Plan releases](../../../skills/sdd-start/references/plan-releases.md) | `01-cobrar-por-transferencia`: `**Proyectos:** web, backend` |
| Design | Si la release toca más de un proyecto, las piezas se agrupan por proyecto. [Design template](../../../skills/sdd-propose/assets/design-template.md) | Secciones `## web` y `## backend` |
| Tasks | Las tareas se agrupan en una sección por proyecto, en lugar de Front-end, Backend e Infraestructura. [Tasks template](../../../skills/sdd-propose/assets/tasks-template.md) | Secciones `## web` y `## backend` |
| Implement | Primero se comprueba que los proyectos estén clonados. Las ramas, los commits y los pull requests siguen [Git en un workspace](../../framework/git.md#workspace). [Implement](../../../skills/sdd-apply/references/implement.md) | La rama `feat/transferencias/01-cobrar-por-transferencia` en web y backend |
| Verify | La release debe estar en la rama principal de cada proyecto. [Verify](../../../skills/sdd-apply/references/verify.md) | Se fusionan los pull requests de web y backend |
| Close change | Todo el knowledge va al workspace, y se regenera el catálogo. [Close change](../../../skills/sdd-close/references/close-change.md) | `features/transferencias.md` con `**Proyectos:** web, backend, admin` |

Las claves de cada stage se comprueban con catalog.py, que nunca escribe en este modo:

```sh
python3 <carpeta de okf-create>/scripts/catalog.py --root recompensas-ws --projects web,backend
```

```text
web      projects/web      clonado
backend  projects/backend  no clonado
```

Con `--require-cloned`, que usa Implement, si falta un proyecto se detiene:

```text
Error: El proyecto `backend` no está en `projects/backend`. Clónalo antes de implementar
```

Un [quick-change](../../sdd/rules.md#quick-change) puede tocar varios proyectos: los nombra en la línea `**Proyectos:**` de su `plan.md`, que separa las tareas por proyecto. Sus ramas, commits y pull requests siguen las mismas reglas.

Cada repositorio recibe solo lo suyo:

| Repositorio | Qué recibe |
| --- | --- |
| `recompensas-ws` | Los documentos del change y, al cerrarlo, el knowledge y el catálogo |
| `projects/web` | Los commits de las tareas de la sección `## web` y su pull request |
| `projects/backend` | Los commits de las tareas de la sección `## backend` y su pull request |

Al cambiar código de un proyecto, [Code rules](../../../skills/code-rules/SKILL.md) también lee el `AGENTS.md` y el `docs/rules.md` de ese proyecto.
