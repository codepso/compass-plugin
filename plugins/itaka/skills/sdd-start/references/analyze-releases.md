# Analyze releases

## Entradas

- Change: `<project>/docs/changes/<change>/`.
- Fuentes: `overview.md`, índices, documentos de las releases, decisiones compartidas enlazadas y dependencias.

## Reglas de referencia

Lee las [reglas de Releases](releases.md#reglas) antes de analizar el change.

## Instrucciones de análisis

Este procedimiento analiza el conjunto de releases de un change y entrega un diagnóstico; no modifica archivos.

1. Lee los `AGENTS.md` aplicables, el índice y el overview del change, sus documentos finales si existen, `releases/index.md`, todos los índices, `debt.md` y demás documentos de sus releases y el diseño compartido. Consulta [Change structure](../../../knowledge/sdd/change-structure.md) para la ubicación de los documentos y [OKF organize](../../okf-organize/SKILL.md) para las convenciones generales de títulos y enlaces.
2. Inventaría las releases en el orden del índice. Para cada una, identifica su resultado, criterios de aceptación, tareas, verificación, despliegue y dependencias explícitas. Marca como desconocido lo que no esté documentado; no lo infieras del nombre de la carpeta.
3. Contrasta el inventario con las reglas de referencia. Comprueba la numeración y el orden, las dependencias, la unidad verificable y desplegable, la cobertura de los criterios por tareas, las decisiones técnicas compartidas, las decisiones pospuestas en `debt.md` y la navegación de los índices. Si falta un documento que corresponde a un stage todavía pendiente, indica en qué stage se crea. Señala tareas que solo corresponden a releases posteriores.
4. Presenta cada hallazgo con ruta, evidencia, regla incumplida, efecto y ajuste concreto. Distingue problemas dentro de una release de problemas de secuencia entre releases. Si no hay evidencia suficiente, registra una pregunta en lugar de inventar una solución.

## Resultado

| Release o secuencia | Hallazgo | Evidencia | Regla | Ajuste propuesto |
| --- | --- | --- | --- | --- |

Incluye un resumen del orden propuesto solo si el orden actual necesita cambios. No declares una release lista para ejecutarse cuando queden dependencias o criterios sin verificar.
