# Releases

## Antes de empezar

Entradas: el change, su objetivo, los hallazgos de investigación y las releases existentes, si las hay.
Comprueba que Discover esté completo según sus [reglas](discover.md#reglas). Si no lo está, complétalo primero con [Discover](discover.md). Si algún dato `Pendiente` afecta a una release, pregunta al usuario si continúa o vuelve a Discover.

## Pasos

1. Identifica qué pide el usuario:
   - Proponer releases («Planifica las releases de este change a partir de su research», «Propón cómo dividir el change en releases»): sigue Plan releases.
   - Revisar las releases existentes («Analiza las releases de este change», «Revisa el orden y las dependencias de las releases»): sigue Analyze releases.
   - Si encaja con ambos, pregunta cuál quiere.
2. Al proponer releases, aplica [Seguimiento del change](../../../knowledge/sdd/rules.md#seguimiento-del-change) al empezar y al terminar. Una revisión de solo lectura no cambia el stage.

## Reglas

1. Dentro de cada change, las carpetas de `releases/` se nombran `NN-<verbo>-<feature>/`, con números consecutivos de dos dígitos (`01`, `02`, `03`) según prioridad y orden de ejecución. `releases/index.md` las presenta como lista numerada en ese mismo orden.
2. Cada release pertenece a una solo change y define un resultado acotado, completamente verificable y desplegable una vez cumplidas sus dependencias. Si el trabajo afecta varios changes o requiere resultados que se despliegan por separado, se crean releases separadas.
3. Una release puede depender únicamente de releases con un número menor. Declara cada dependencia explícitamente. Si una dependencia exige otro orden, reorganiza o divide las releases antes de aprobar el plan. Si cambia el orden, renombra las carpetas afectadas y actualiza todos sus enlaces.
4. El prefijo `NN-` se omite del título del `index.md` de la release. Por ejemplo, `01-configurar-acceso-a-aws/index.md` lleva `# Configurar acceso a AWS`. El label del enlace en `releases/index.md` coincide con ese título.

## Al terminar

**Al planificar**, entrega una propuesta con el resultado, el orden y las dependencias de cada release. Tras la aprobación, quedan creadas las releases acordadas y actualizado el `overview.md`.

Por ejemplo, al aprobar la primera release de `pagos-en-linea` se crean o actualizan estas rutas:

```text
docs/changes/pagos-en-linea/
├── overview.md                         # stage del change Releases Terminado, plan y fila 01
└── releases/
    ├── index.md                         # enlace a la release 01
    └── 01-aceptar-pagos-con-tarjeta/
        ├── index.md
        └── debt.md                      # sin entradas
```

**Al analizar**, entrega un diagnóstico de las releases existentes, por ejemplo «La release 02 depende de la 01 y esa dependencia falta en el plan».

Con Releases termina Start. Sigue Propose, con [`sdd-propose`](../../sdd-propose/SKILL.md), que empieza por la release de menor número.

## Recursos

- [Plan releases](plan-releases.md) — léelo al proponer releases.
- [Analyze releases](analyze-releases.md) — léelo al revisar las releases existentes.
- [Debt template](../assets/debt-template.md) — contenido inicial de `debt.md`; úsalo al crear una release.
