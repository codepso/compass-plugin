# Reglas del proyecto

Reglas para cualquier tarea en este proyecto.

## Veracidad y evidencia

- Contrasta cualquier afirmación sobre el estado actual con código, configuración, pruebas u otra fuente identificable antes de presentarla como vigente.
- Un documento que describe algo propuesto no demuestra que esté implementado ni desplegado.
- Marca una tarea como completada solo cuando la evidencia cubre su resultado y su verificación. Antes de marcarla, explica qué quedó comprobado y qué falta, y registra la evidencia. Si la evidencia es parcial, déjala pendiente. Reutiliza comprobaciones anteriores salvo que haya un motivo concreto para repetirlas.

## Resolución de problemas

1. Define el resultado concreto antes de proponer acciones.
2. Elige el camino más simple que cumpla el objetivo y las restricciones.
3. Menciona las mejoras y los flujos alternativos opcionales y anótalos como deuda, sin convertirlos en requisitos ni implementarlos.
4. Consulta al usuario sobre un flujo alternativo solo cuando sea crítico para cumplir el objetivo.
5. Aprovecha lo que ya existe antes de introducir herramientas, código o procesos.
6. Verifica lo mínimo necesario para confirmar que el objetivo se cumplió.

## Forma de trabajo

- Al explicar términos técnicos, usa lenguaje sencillo y distingue los usos distintos de un mismo término.
- Al trabajar en una carpeta con su propio `AGENTS.md`, aplica también sus instrucciones.

## Documentación

- Consulta `docs/knowledge/index.md` para saber cómo funciona hoy el proyecto y `docs/changes/index.md` para ver los cambios propuestos o en curso.
- Trata `docs/knowledge/` como lo vigente y `docs/changes/` como propuesta.
- Si un cambio modifica algo descrito en `docs/knowledge/`, actualiza ese documento después de implementarlo y verificarlo.
- Antes de crear un documento, busca si el objetivo, requisito o decisión ya está documentado. Actualiza su fuente principal o enlázala; evita copias paralelas.
- No crees documentos vacíos solo para completar una estructura.
- Usa una sola convención de nombres para los recursos. Si uno existente no la cumple, documenta el cambio necesario sin presentarlo como implementado ni alterar la evidencia histórica.
- Si el equipo planifica sus cambios con otra herramienta, sigue su ciclo: no hace falta copiarlos en `docs/changes/`.
- Guarda cada documento en la carpeta que corresponde a su contenido:

| Contenido | Ruta | Qué guarda |
| --- | --- | --- |
| Conocimiento | `docs/knowledge/` | Lo que ya sabemos y hemos verificado del proyecto, como su comportamiento, arquitectura y operación. |
| Cambios | `docs/changes/` | Cambios propuestos o en curso. |
| Investigación | `docs/research/` | Hallazgos y evidencia para tomar decisiones. |
| Recursos | `docs/resources/` | Material de consulta, ejemplos y anexos compartidos. |
| Guías | `docs/resources/guides/` | Guías del proyecto para personas, como instalar, configurar o usar el sistema. |
| Automatización | `docs/automation/` | Solo agentes y prompts: instrucciones escritas para un agente. Si el documento le explica algo a una persona, es una guía, aunque un agente ejecute los pasos. |
| Triage | `docs/triage/` | Documentos pendientes de organizar. |
