# Implement quick-change

Programa las tareas del `plan.md` de un quick-change. El plan ya está aprobado: no pidas aprobar otro.

## Antes de empezar

Comprueba en el `overview.md` que el stage `Plan` esté en `Terminado`, o que `Implement` esté en curso, según [Stages del quick-change](../../../knowledge/sdd/rules.md#stages-del-quick-change).

## Pasos

1. Si `plan.md` tiene la línea `**Proyectos:**`, comprueba que esos proyectos estén clonados. Si falla, detente y muestra su mensaje sin cambiar nada:

   ```sh
   python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace> --projects <claves> --require-cloned
   ```

   Aplica [Workspace](../../../knowledge/framework/git.md#workspace) en los pasos siguientes. Los proyectos son los de esa línea.
2. Comprueba el [repositorio al día](../../../knowledge/framework/git.md#repositorio-al-día). Registra el stage `Implement` y haz su [commit de planificación](../../../knowledge/framework/git.md#commits-de-planificación) en la rama principal.
3. Con `Git: sin remoto` en la salida de Repository, no preguntes: trabaja en la rama actual, según [Repositorio sin remoto](../../../knowledge/framework/git.md#repositorio-sin-remoto). Si no, pregunta: «¿Trabajamos en una rama nueva, `<rama>`, o directamente en `<rama actual>`?», con el nombre de rama de [Git](../../../knowledge/framework/git.md#ramas), y espera la respuesta. Si el usuario ya lo indicó, no preguntes.
4. Programa las tareas en orden, aplicando [Code rules](../../code-rules/SKILL.md). Antes de cada una, comprueba que no necesite algo que el plan no dice. Si lo necesita, sigue [Si se complica](#si-se-complica).
5. Cuando la comprobación de la tarea pase, márcala como `- [x]` en `plan.md` y haz su commit según [Git](../../../knowledge/framework/git.md#commits). Si el `overview.md` tiene la línea `**Workspace:**`, ejecuta antes `python3 <carpeta de sdd-apply>/scripts/check_shared.py --root <proyecto> --change <change>`. Si falla, no hagas el commit: muestra su mensaje y detente.
6. Con todas las tareas marcadas, registra `Terminado` en el stage `Implement`.
7. Si trabajaste en una rama nueva, pide confirmación para abrir el pull request según [Git](../../../knowledge/framework/git.md#pull-requests). Con un pull request, detente aquí: Verify empieza cuando esté revisado y fusionado, al usar otra vez `sdd-apply`.

## Si se complica

Vuelve a comprobar las cuatro [reglas del quick-change](../../../knowledge/sdd/rules.md#quick-change).

- **Si alguna deja de cumplirse,** aplica [Cuando deja de ser sencillo](../../../knowledge/sdd/rules.md#cuando-deja-de-ser-sencillo). No la des por aceptada.
- **Si se siguen cumpliendo,** explica el ajuste y pide aprobación. Con ella, corrige `plan.md` y continúa.

## Al terminar

Informa lo que cambió, las comprobaciones y sus resultados. Continúa en [Verify quick-change](verify-quick-change.md), salvo que haya un pull request sin fusionar.
