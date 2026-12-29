# Implement infrastructure

## Pasos

1. Lee las fuentes y comprueba qué tareas están aprobadas, qué dependencias están cumplidas y cuál es el estado actual. La planificación no demuestra que un recurso ya exista.
2. Elige el siguiente paso concreto y verificable. Antes de ejecutarlo, explica qué archivos o recursos cambiarán, los comandos previstos, los efectos locales relevantes (por ejemplo, descargas o archivos generados) y cómo se verificará el resultado. Pide confirmación explícita para ese paso y espera la respuesta.
3. Ejecuta solo el paso confirmado aplicando [Code rules](../../code-rules/SKILL.md). Si surge un efecto relevante que no se explicó, presenta el ajuste y espera una nueva confirmación.
4. Verifica el resultado con la comprobación necesaria. Muestra la evidencia relevante y cualquier diferencia frente a lo esperado. Si falla, diagnostica y propone el siguiente paso antes de modificar algo más.
5. Repite el ciclo hasta completar las tareas. Cuando haya una vista previa y una ejecución que modifica recursos, como `terraform plan` y `terraform apply`, muestra la vista previa y confirma la ejecución por separado.
6. Comprueba los criterios de aceptación con las pruebas necesarias e informa qué quedó implementado, qué evidencia lo demuestra y qué sigue pendiente.

Mantén cada explicación y verificación proporcionadas al riesgo del paso.
