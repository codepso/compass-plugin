# Plan

## Antes de empezar

Entradas: el `overview.md` del change y el código que va a cambiar.
Comprueba que su `overview.md` tenga `**Type:** quick-change`. Si no la tiene, es un change completo: sigue [Stage que toca](../../../knowledge/sdd/rules.md#stage-que-toca).

## Pasos

1. Registra el stage `Plan` según [Stages del quick-change](../../../knowledge/sdd/rules.md#stages-del-quick-change).
2. Lee los `AGENTS.md` aplicables, la feature vigente en `docs/knowledge/`, si existe, y el código que va a cambiar. Pregunta solo lo que no puedas averiguar y sea necesario para el plan.
3. Completa `plan.md` con la [plantilla](../assets/plan-template.md). En la sección `Reglas`, comprueba otra vez las cuatro [reglas del quick-change](../../../knowledge/sdd/rules.md#quick-change) con el plan escrito. No agregues mejoras que el usuario no pidió.
4. Comprueba el plan:

   ```sh
   python3 <carpeta de sdd-propose>/scripts/check_plan.py --root <proyecto> --change <change>
   ```

   Corrige los errores de formato. En un workspace, comprueba también las claves de la línea `**Proyectos:**` con `python3 <carpeta de okf-create>/scripts/catalog.py --root <workspace> --projects <claves>`.
5. Si una regla no se cumple, aplica [Cuando deja de ser sencillo](../../../knowledge/sdd/rules.md#cuando-deja-de-ser-sencillo) y recomienda el change completo. Si el usuario prefiere seguir con el quick-change sin quitar nada, escribe en esa regla `No cumple` con el motivo y que el usuario aceptó continuar.
6. Presenta el plan completo y espera la aprobación explícita. No cambies código.
7. Con la aprobación, marca el stage `Plan` como `Terminado`. No empieces a programar hasta que el usuario lo pida.

## Al terminar

Entrega: el `plan.md` aprobado.
Comprueba: que `check_plan.py` no informe errores.
Informa: la ruta, las tareas y que sigue Apply, con [`sdd-apply`](../../sdd-apply/SKILL.md).

## Recursos

- [Plan template](../assets/plan-template.md) — formato de `plan.md`; úsalo al redactarlo.
- [Check plan](../scripts/check_plan.py) — comprueba el número de tareas, la evidencia de las reglas y que cada punto tenga su tarea.
