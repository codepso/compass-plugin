# Rules

Estas reglas de Markdown e instrucciones compartidas se aplican a los componentes de Codepso Compass.

## Base documental

Un proyecto tiene base documental cuando existen:

- `docs/index.md`.
- `docs/knowledge/index.md`.
- `docs/changes/index.md`.

## Documentación existente

Aplica cuando `docs/` ya tiene documentos y falta la [base documental](#base-documental), es decir, Compass aún no la ha preparado.

1. Antes de proponer cambios, avisa que el proyecto ya usa `docs/` y resume lo que encontraste.
2. No muevas, renombres ni elimines esos documentos salvo que el usuario pida expresamente reorganizar la documentación existente; pedir que se cree la documentación no basta. Si no cumplen las reglas, informa la diferencia.
3. Si un generador de sitios usa `docs/`, como MkDocs, Docusaurus o GitHub Pages, explica cómo afectarían los cambios al sitio.

La [aprobación de cambios](#aprobación-de-cambios-en-archivos) sigue aplicando.

## Research

Research guarda lo aprendido al investigar una pregunta antes de decidir: hechos con su fuente, hipótesis, alternativas, riesgos y preguntas abiertas. Distingue los hechos respaldados de las hipótesis y las decisiones propuestas.

No es conocimiento vigente: solo lo aprobado y verificado pasa a `knowledge/`. Su carpeta se elige según [Ubicación de documentos](directory-structure/base.md#ubicación-de-documentos).

## Conocimiento vigente

Al escribir en `knowledge/`, describe solo el comportamiento verificado, sus reglas y las excepciones que cambian su interpretación. No copies la investigación ni expliques el código: enlázalo. De una decisión técnica, registra solo su motivo. No añadas introducciones, conclusiones, resúmenes que repitan lo ya dicho ni secciones vacías.

## Títulos e índices

1. Cada `.md` tiene contenido y un solo título principal `#`. El título de `index.md` corresponde al nombre de su carpeta. En los demás archivos, corresponde al nombre del archivo sin extensión. Convierte los guiones en espacios y escribe solo la primera letra en mayúscula, como en `specification.md` → `# Specification`. Las siglas y los nombres propios conservan su forma habitual (`pagos-qr` → `# Pagos QR`, `stripe-webhooks` → `# Stripe webhooks`, `okf-create` → `# OKF create`). El índice principal de un proyecto con nombre oficial conserva su capitalización (`compass/index.md` → `# Codepso Compass`).
2. En cada `index.md`, coloca la lista breve de navegación después del título, sin introducción ni subtítulos. Si aún no hay destinos, basta con el título. El texto de cada enlace coincide exactamente con el título principal del documento o índice de destino, sin `# `. Puede ir seguido de una descripción breve.
3. Comprueba que los destinos y los fragmentos de los enlaces existan.

## Instrucciones compartidas

1. Compara las instrucciones por significado, destinatario, ámbito, condiciones, prioridad y excepciones. Considera duplicadas solo las que exigen la misma conducta en las mismas condiciones. Si difieren, conserva cada variante e informa la diferencia.
2. Cuando al menos dos documentos repiten una instrucción equivalente, comprueba primero si ya existe una regla canónica en Framework o en las reglas del componente correspondiente y sustituye las copias por enlaces. Para las demás instrucciones compartidas, propón extraerlas a un solo `common.md` en la carpeta común más cercana desde la que ambos puedan enlazarla. Si ya existe allí, actualízalo. No traslades instrucciones a un ámbito superior si eso amplía su aplicación. Usa `# Common` como título; si el archivo está en `docs/`, enlázalo desde el `index.md` de su carpeta con el label `Common`.
3. Sustituye cada repetición por una referencia explícita al apartado compartido que indique leerlo antes de aplicar las instrucciones del documento. No supongas que un agente carga automáticamente los archivos enlazados. Conserva las instrucciones particulares y excepciones locales; evita ciclos de referencias y cambios de precedencia.

## Aprobación de cambios en archivos

Al crear u organizar documentación mediante OKF, antes de crear, editar, mover o eliminar archivos, presenta un plan breve con los cambios concretos y las rutas afectadas. Espera la aprobación explícita del usuario y aplica solo los cambios aprobados. Si el usuario ya aprobó esos cambios, no solicites de nuevo la misma autorización.
