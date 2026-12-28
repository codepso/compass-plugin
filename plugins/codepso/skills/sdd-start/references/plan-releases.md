# Plan releases

## Entradas

- Change en `<project>/docs/changes/<change>/` y su `overview.md`.
- Hallazgos en `research/` del change y fuentes pertinentes enlazadas desde la investigación del ámbito.
- Releases existentes y decisiones acordadas, si las hay.

## Instrucciones

1. Lee los `AGENTS.md` aplicables, el objetivo del change y su investigación. Si falta la estructura inicial, crea el change con [Create](create.md). Si los hallazgos son insuficientes, deja pendientes las releases afectadas y presenta las preguntas concretas que Discover debe resolver.
2. Si ya hay releases, aplica [Analyze releases](analyze-releases.md) y conserva sus resultados y decisiones vigentes. Los documentos que corresponden a stages posteriores pueden estar pendientes. Usa el diagnóstico para evitar duplicar resultados y detectar cambios de secuencia necesarios.
3. Propón el conjunto de releases necesario para alcanzar el objetivo. Para cada release, define un resultado que se pueda verificar y desplegar una vez cumplidas sus dependencias. Justifica su alcance con los hallazgos pertinentes y ordénala según las [reglas de Releases](releases.md#reglas). Aplica las [decisiones de alcance](#decisiones-de-alcance) a los casos y mejoras encontrados en el research. Si el `discover.md` tiene la sección `Paso a change completo`, la primera release incluye sus tareas terminadas, marcadas con `- [x]`.
4. Empieza la propuesta con esta explicación, adaptando el ejemplo a las releases propuestas:

   > Un **change** es una modificación del sistema con un objetivo, de cualquier tamaño: desde cambiar el color de un botón hasta un sistema de pagos. Se entrega en una o varias **releases**: entregas pequeñas, en orden, que se pueden probar y desplegar por separado. Cada release recorre sus propias phases (Propose, Apply y Close), y el change termina cuando todas están cerradas.
   >
   > ```text
   > pagos-en-linea (change)
   > ├── 01 Aceptar pagos con tarjeta   Propose → Apply → Close
   > └── 02 Reembolsar pagos            Propose → Apply → Close
   > ```

   Después, presenta la tabla de resultados y las rutas que cambiarían. Incluye las preguntas pendientes y cualquier ajuste a las releases existentes. Espera la aprobación explícita antes de aplicar cambios.
5. Aplica solo los ajustes aprobados y actualiza los enlaces si cambian rutas existentes. Crea las carpetas numeradas y los `index.md` de las releases nuevas aprobadas. En un [workspace](../../../knowledge/okf/directory-structure/workspace.md), escribe en el `index.md` de cada release nueva, debajo de su descripción, la línea `**Proyectos:** <claves>` con los proyectos que toca, tomados de la tabla «Proyectos afectados» del `discover.md`, como `**Proyectos:** web, backend`, y compruébalas con `python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace> --projects <claves>`. Fuera de un workspace, no escribas esa línea. En cada release nueva, crea un `debt.md` sin entradas a partir de la [plantilla](../assets/debt-template.md) y enlázalo desde su índice con el texto `Debt`. Actualiza `releases/index.md` y aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) para actualizar la tabla de seguimiento.
6. Crea o actualiza la sección `## Plan de releases` debajo de la tabla de seguimiento de `overview.md`. Registra el resultado acordado, las dependencias y los enlaces a los hallazgos pertinentes por número de release. Conserva los acuerdos vigentes. Entrega a Specify la ruta de cada release acordada y su contexto. Los requisitos detallados, el diseño y las tareas se documentan en sus respectivos stages.

## Decisiones de alcance

Al leer el `research/` del change, identifica los casos y las mejoras que podrían cambiar una release. Explica qué podría ocurrir o qué problema resolvería la mejora. Usa las [reglas de investigación](../../okf-research/SKILL.md#escenarios-y-recomendaciones) para estimar la probabilidad y el impacto de cada caso.

Si es un caso de probabilidad media o alta, o una mejora que vale la pena considerar, pregunta al usuario qué quiere hacer y si afecta a toda el change o a una release en particular.

- **Incluir.** Anota qué debe cubrir la release y qué habrá que comprobar. Incluye en el plan lo que haga falta para cumplir un requisito, verificar el resultado o poder entregar el cambio.
- **Posponer.** Deja la decisión acordada en el plan de la release para que [Design](../../../knowledge/sdd/rules.md#deuda-por-release) la registre en `debt.md`.
- **Descartar.** Deja constancia de que se decidió dejarlo fuera del alcance.
- **Pendiente.** Si todavía falta decidir, déjalo como pregunta en el plan.

## Resultado

| Release | Nombre y ruta propuesta | Resultado verificable | Depende de | Evidencia de research |
| --- | --- | --- | --- | --- |

Después de aplicar la aprobación, informa las rutas creadas o modificadas y las decisiones pendientes.
