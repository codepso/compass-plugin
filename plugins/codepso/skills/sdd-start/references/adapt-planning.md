# Adapt planning

Procedimiento para adaptar una planificación existente a Compass.

En Discover, los ajustes pueden reubicar releases y documentos existentes y completar la [estructura inicial del change](anatomy.md#estructura-inicial-del-change). Deja las releases nuevas y las divisiones para [Releases](releases.md). Deja la creación de documentos de release para los stages correspondientes.

## Pasos

1. Pide el proyecto de software y la carpeta existente que se adaptará, si el usuario no los indicó. El destino es `docs/changes/` del proyecto. Las reglas de referencia son la [estructura de Codepso Compass](../../../knowledge/sdd/change-structure.md) y las [reglas de Releases](releases.md#reglas).
2. Lee los `AGENTS.md` aplicables e inventaría cada carpeta y archivo de la carpeta existente, incluso las vacías. Identifica el contenido de cada objetivo, alcance, requisito, diseño, tarea, investigación y anexo; no deduzcas su función solo por el nombre. Distingue decisiones técnicas propias de una release de las compartidas por varias releases.
3. Asigna cada release existente a un change estable y comprueba su resultado y dependencias con la regla de referencia. Si una carpeta mezcla varios changes o resultados que necesitan despliegues separados, identifica los documentos y requisitos de cada uno y registra la división como propuesta para Releases. Marca como `Requiere decisión` las divisiones que exijan aclarar o recuperar contenido.
4. Identifica el destino de los documentos existentes:
   - Ubica `specification.md`, `design.md` y `tasks.md`.
   - Si hay un `proposal.md` previo, conserva el archivo y señala qué objetivo, contexto y límites verificables servirán para [la especificación](../../sdd-propose/assets/specification-template.md), y qué antecedentes servirán para investigación.
   - Si hay varias specs que requieren releases separadas, identifica su change dueño y deja la separación como propuesta para Releases.
   - Registra conflictos o fusiones necesarias con sus requisitos y verificaciones para que se revisen en el stage correspondiente.
   - Identifica las decisiones compartidas y la primera release que las necesita.
   - Señala las decisiones de diseño que solo estén en `research/` o `resources/`.
5. Incluye en el plan los ajustes de cada change:
   - Aplica [Overview del change](anatomy.md#overview-del-change) y [Deuda del change](anatomy.md#deuda-del-change).
   - Completa los índices del árbol base y actualiza los existentes conforme a [OKF organize](../../okf-organize/SKILL.md). Para `releases/index.md` y los índices de las releases, aplica la regla de referencia.
   - Conserva la deuda registrada y señala los `debt.md` de release faltantes para el stage correspondiente.
   - Conserva el diseño y la deuda compartidos del change para revisarlos mediante [Close change](../../sdd-close/references/close-change.md).
   - Conserva los índices de `docs/research/` y `docs/resources/` en la raíz del ámbito.
6. Comprueba los enlaces existentes antes de proponer movimientos. Conserva la investigación y los anexos propios de un change en sus carpetas `research/` y `resources/`; los materiales compartidos por el ámbito van en las carpetas raíz de `docs/`. Enlaza el material desde las releases que lo utilizan. No muevas contenido a `knowledge/` mediante este procedimiento.
7. Presenta una fila por cada ruta existente y por cada archivo necesario que falte, con las colisiones, los enlaces afectados y las decisiones pendientes. Si la solicitud solo pide analizar, entrega este diagnóstico sin cambios y termina.
8. **Detente y pide aprobación explícita** del plan con rutas concretas. Solo después aplica únicamente las filas aprobadas, actualiza enlaces y verifica índices y destinos.

## Resultado

| Ruta actual o archivo faltante | Función | Ajuste concreto | Ruta final | Enlaces afectados | Estado |
| --- | --- | --- | --- | --- | --- |

Usa `Sin cambios`, `Por adaptar` o `Requiere decisión` durante el diagnóstico. Después de aplicar, usa `Aplicado`, `Sin cambios` o `Requiere decisión` e informa cualquier enlace roto.
