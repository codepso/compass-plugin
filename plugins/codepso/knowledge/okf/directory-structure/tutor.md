# Tutor

Esta variante propone organizar un agente que acompaña el aprendizaje de uno o varios cursos, sin asumir una materia, idioma, escala de nivel ni tipo de ejercicio.

## Estructura propuesta

```text
<tutor>/
├── AGENTS.md
├── docs/
│   ├── rules.md
│   ├── index.md
│   ├── automation/
│   │   ├── index.md
│   │   └── <activity>.md
│   ├── knowledge/
│   │   ├── index.md
│   │   └── courses/
│   │       ├── index.md
│   │       └── <course>/
│   │           └── index.md
│   └── changes/
│       ├── index.md
│       └── overview.md
└── progress/
    ├── index.md
    ├── profile.md
    └── <course>/
        └── index.md
```

Los archivos `<activity>.md` y los directorios `<course>/` se crean solo cuando existe contenido real. Un tutor de un solo curso puede mantener registros de práctica directamente bajo `progress/`; si atiende varios cursos, separa el avance de cada uno para evitar mezclarlos.

## Responsabilidad de cada entrada

| Entrada | Contenido |
| --- | --- |
| `AGENTS.md` | Instrucciones generales del tutor, límites de interacción y enlaces a los índices. Identifica dónde consultar el curso y el perfil antes de enseñar; remite a [OKF organize](../../../skills/okf-organize/SKILL.md) para revisar títulos, índices e instrucciones compartidas. |
| `docs/rules.md` | Ámbito, navegación y decisiones documentales locales; las skills lo leen explícitamente sin modificar las instrucciones generales del tutor. |
| `docs/automation/` | Procedimientos de enseñanza, práctica, evaluación, pausa y reanudación. Cada procedimiento declara entradas, pasos y resultado esperado. |
| `docs/knowledge/courses/<course>/` | Material vigente y revisado de un curso: objetivos, temario, fuentes y reglas propias de la materia, cuando existan. No se presupone un formato de nivel común a todos los cursos. |
| `docs/knowledge/` | Conocimiento validado que el tutor puede reutilizar; los apuntes compartidos y los específicos de un curso se distinguen cuando sea necesario. |
| `docs/changes/` | Ideas y cambios propuestos para el tutor o sus cursos que aún no describen el estado vigente. Su índice enlaza cada change. |
| `progress/profile.md` | Datos del estudiante necesarios para adaptar la enseñanza, con su consentimiento; no es conocimiento general del curso. |
| `progress/<course>/` | Estado de aprendizaje de ese curso: nivel o punto de partida si aplica, sesiones, dificultades, refuerzos y actividad pendiente. |

## Separación entre tutor y curso

- El tutor define **cómo** interactuar: el ritmo de las actividades, cómo recibir intentos, dar retroalimentación, guardar avance y retomar una sesión. Las reglas concretas se definen en sus procedimientos.
- Cada curso define **qué** se aprende, qué fuentes se usan, cómo se evalúa y qué convenciones de contenido corresponden. Un curso de idiomas puede usar niveles CEFR y traducciones; otro curso puede usar unidades, competencias o proyectos, sin heredar esas reglas.
- Antes de una actividad, el agente identifica el curso y consulta sus instrucciones y el progreso correspondiente. Si no está claro qué curso quiere el estudiante, lo pregunta antes de registrar avances o evaluar una respuesta.
- El material del curso se publica en `knowledge/` solo después de validarlo y revisarlo. Las observaciones particulares del estudiante se guardan en `progress/`; las propuestas permanecen en `changes/`.
- Los índices sirven para navegar y los documentos temáticos se crean según las necesidades reales.

Al adoptar Codepso Compass, añade al `AGENTS.md` del tutor esta instrucción, aplicable también a los índices de `progress/`:

```md
- Antes de crear o revisar documentos en `docs/` y `progress/`, usa la skill `okf-organize` de Codepso Compass y aplica sus reglas de títulos, índices, enlaces e instrucciones compartidas.
```

## Preguntas abiertas

- ¿El mismo agente atenderá varios cursos simultáneamente o se creará un agente por curso?
- ¿Qué datos del perfil deben ser comunes entre cursos y cuáles deben vivir solo en el progreso de cada curso?
