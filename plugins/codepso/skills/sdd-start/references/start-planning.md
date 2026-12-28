# Start planning

Procedimiento para iniciar la planificación de un change.

## Pasos

1. Pide el nombre del change si el usuario aún no lo indicó. Si el ámbito es ambiguo, pregunta dónde se planificará. Espera esos datos antes de continuar. Recoge también la idea, el problema, las fuentes y la planificación relacionada si el usuario los aporta.
2. Lee los `AGENTS.md` aplicables y busca el change en `docs/changes/`. Usa el nombre de la feature en minúsculas y con guiones. Si el change no tiene carpeta, créala antes con [Create](create.md).
3. Si el usuario plantea una pregunta de investigación, investígala con [OKF research](../../okf-research/SKILL.md), sin que el usuario tenga que pedirlo, y usa los hallazgos según [Research](research.md).
4. Crea o completa `docs/changes/<change>/discover.md` con lo acordado, usando la [plantilla de Discover](../assets/discover-template.md). Si lo creas, enlázalo desde el `index.md` del change con el texto `Discover`, después de `Overview`. Reúne lo descubierto sobre el requerimiento:
   - **Objetivo.** El requerimiento acordado con el usuario, el mismo del `overview.md`.
   - **Proyectos afectados.** Una fila por proyecto, con el cambio que recibe. En un [workspace](../../../knowledge/okf/directory-structure/workspace.md), es decir, si existe `.codepso/workspace.yml`, propón los proyectos desde `docs/catalog.md`, escribe en la primera columna su clave de `workspace.yml`, como `backend`, y compruébalas con el comando siguiente antes de presentarlas. Si falla, corrige la clave. Fuera de un workspace, escribe el nombre del proyecto.

     ```sh
     python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace> --projects <claves>
     ```

   - **Integraciones.** Otros proyectos y servicios de terceros con los que se conecta el trabajo, y para qué. Si no hay, escribe «Ninguna».
   - **Datos inciertos.** Escribe `Pendiente` y pregunta al usuario; no los inventes.
   - **Contenido previo.** Conserva el contenido válido que ya tenga.

## Resultado

Informa el nombre y la ruta del change, si ya tiene carpeta y si completaste `discover.md`. Si investigaste una pregunta, resume el estado actual, las fuentes, los hallazgos, las incertidumbres y dónde quedaron las notas.
