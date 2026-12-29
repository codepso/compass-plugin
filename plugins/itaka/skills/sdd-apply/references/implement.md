# Implement

## Antes de empezar

Entradas: la especificación, el `tasks.md` aprobado, el diseño si existe y el estado comprobable del código o los recursos afectados.

## Pasos

1. En un workspace, antes de cualquier otro paso, comprueba que cada proyecto de la línea `**Proyectos:**` del `index.md` de la release esté clonado con el comando siguiente. Si falla, detente y muestra su mensaje sin cambiar nada:

   ```sh
   python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace> --projects <claves> --require-cloned
   ```

   Si todos están clonados, aplica [Workspace](../../../knowledge/framework/git.md#workspace) en los pasos siguientes.
2. Comprueba el [repositorio al día](../../../knowledge/framework/git.md#repositorio-al-día). Aplica la regla de [Seguimiento de releases](../../../knowledge/sdd/rules.md#seguimiento-de-releases) al iniciar Implement y haz su [commit de planificación](../../../knowledge/framework/git.md#commits-de-planificación) en la rama principal, para que el estado de la release se vea antes de crear cualquier rama.
3. Con `Git: sin remoto` en la salida de Repository, no preguntes: trabaja en la rama actual, según [Repositorio sin remoto](../../../knowledge/framework/git.md#repositorio-sin-remoto). Si no, pregunta: «¿Trabajamos en una rama nueva, `<rama>`, o directamente en `<rama actual>`?», con el nombre de rama de [Git](../../../knowledge/framework/git.md#ramas). Espera la respuesta. Con una rama nueva, créala antes de cambiar archivos. Si el `discover.md` del change indica una `**Rama:**` que sigue sin fusionar, no preguntes: continúa en ella según [Ramas](../../../knowledge/framework/git.md#ramas).
4. Identifica el tipo de cambio de cada parte de la release:
   - Código o configuración de una aplicación: sigue [Implement software](implement-software.md).
   - Infraestructura o servicios externos, como AWS, DNS o Twilio, incluso si se administran con código como Terraform: sigue [Implement infrastructure](implement-infrastructure.md).
   - En una release mixta, aplica cada procedimiento a su parte.
5. Aplica la regla de seguimiento al completar Implement.
6. Si trabajaste en una rama nueva, pide confirmación para abrir el pull request según [Git](../../../knowledge/framework/git.md#pull-requests) y espera la respuesta. Con un pull request, detente aquí: Verify empieza cuando esté revisado y fusionado, al usar otra vez `sdd-apply`.

## Reglas

- Implementa todas las tareas del `tasks.md` que no estén en `- [x]`. Implement no termina con tareas pendientes: si una no se puede completar, informa el motivo y deja el stage `En progreso`.
- Cuando una tarea pase su verificación, márcala como `- [x]` en el `tasks.md` y haz su commit según [Git](../../../knowledge/framework/git.md#commits). Si el `overview.md` del change tiene la línea `**Workspace:**`, es un change autorizado en un [proyecto migrado](../../../knowledge/okf/directory-structure/workspace.md#trabajar-en-un-proyecto-migrado): antes del commit, ejecuta `python3 <carpeta de sdd-apply>/scripts/check_shared.py --root <proyecto> --change <change>`. Si falla, no hagas el commit: muestra su mensaje y detente, porque el change debe continuar desde el workspace. Si la rama tiene un [commit provisional](../../../knowledge/framework/git.md#commits-provisionales), termina esa tarea primero y reemplázalo.
- Si aparece un cambio de alcance o una decisión que altera lo aprobado, explica el ajuste y pide aprobación antes de incorporarlo.
- No agregues recursos, controles o pruebas opcionales sin una decisión que los incorpore a la release.
- Documenta las decisiones técnicas en el diseño, no en el informe.

## Al terminar

Entrega: los cambios en el código, la configuración o los recursos, un commit por tarea, el `tasks.md` con todas las tareas marcadas, el pull request si se aprobó abrirlo y un informe.
Comprueba: los criterios de aceptación con las pruebas necesarias.
Informa: lo que cambió, las comprobaciones realizadas, sus resultados y los pendientes.

Por ejemplo, al implementar pagos con tarjeta, un proyecto de software podría recibir estos cambios:

```text
src/checkout/payment.ts         # actualiza el pedido al confirmar el pago
tests/checkout/payment.test.ts  # comprueba el comportamiento con un pago aprobado
```

Para un cambio de infraestructura, el informe identifica los recursos cambiados y la evidencia de la comprobación.

Continúa en [Verify](verify.md) con el cambio y la evidencia, salvo que haya un pull request sin fusionar.

## Recursos

- [Implement software](implement-software.md) — léelo para cambios de aplicación.
- [Implement infrastructure](implement-infrastructure.md) — léelo para cambios de infraestructura o servicios externos.
