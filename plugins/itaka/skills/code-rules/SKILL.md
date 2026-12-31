---
name: code-rules
description: >-
  Itaka: Aplicar las reglas de Itaka al cambiar código, pruebas, configuración, dependencias, scripts o infraestructura.
  Usar antes de cualquier cambio de ese tipo, dentro o fuera de una release de SDD. Solo en un proyecto con .itaka/config.yaml o si se invoca la skill o se nombra Itaka.
  No usar para cambios solo de documentación ni para consultas de solo lectura.
compatibility: Requiere Python 3.10 o posterior, git y GitHub CLI.
---

# Aplicar reglas al cambiar código

## Antes de empezar

Cumple [Activation](../../knowledge/framework/activation.md).

Entradas: el cambio solicitado y el estado actual de los archivos afectados.
Lee: `docs/rules.md` y las instrucciones del proyecto que regulen el área del cambio. En un workspace, al cambiar código en `projects/<path>/`, lee también el `AGENTS.md` y el `docs/rules.md` de ese proyecto, si existen; si contradicen las del workspace, prevalecen las del proyecto en su código. Si una instrucción del proyecto es más específica que estas reglas, prevalece la del proyecto, salvo en ramas, commits y pull requests, donde prevalece [Git](../../knowledge/framework/git.md).

## Pasos

1. Antes de editar, busca la implementación, convención o función que ya cubra el comportamiento.
2. Aplica las [reglas](#reglas) mientras haces el cambio.
3. Valida con las pruebas y comprobaciones propias del proyecto.
4. Actualiza la documentación afectada según [Documentación del cambio](#documentación-del-cambio).

## Reglas

### Cambios en el código

- Sigue la organización, las convenciones y la dirección de dependencias que ya tiene el proyecto.
- No copies lógica. Si la misma lógica aparece en más de un lugar, extráela a una única función en el módulo responsable, migra todos sus usos en el mismo cambio y añade una prueba directa.
- Usa nombres explícitos, flujo directo y funciones con una sola responsabilidad. No introduzcas abstracciones, capas de configuración ni frameworks propios cuando baste una función.
- Elige el idioma de los nombres, los comentarios y los textos según [Language](../../knowledge/framework/language.md).
- Usa los comentarios para explicar razones o restricciones no evidentes, no lo que el código ya dice.
- Al mover o eliminar código, actualiza todos sus usos y pruebas en el mismo cambio. Conserva alias de compatibilidad solo si la política de compatibilidad del proyecto lo exige.
- No cambies de paso un componente compartido y estable, como la autenticación, las credenciales, las cachés o los contratos públicos. Si el cambio es imprescindible, explica antes por qué, acótalo y añade pruebas de regresión. No crees mecanismos paralelos.

### Seguridad y efectos secundarios

- Valida las entradas, el contexto y los permisos antes de cualquier efecto secundario, como la autenticación, las llamadas de red, los cambios en procesos o la escritura de archivos, y prueba que una entrada rechazada no produce efectos.
- Comprueba la autorización donde se ejecuta la acción, no solo en la interfaz.
- No incluyas secretos en salidas, logs, mensajes de error, documentación ni ejemplos.
- Los errores dirigidos al usuario explican qué falló y cuál es el siguiente paso.

### Entorno y publicación

- No ejecutes sin confirmación del usuario comandos que cambien instalaciones locales o globales, dependencias o entornos compartidos.
- Tras cambiar las dependencias o la versión, sincroniza el entorno antes de validar. Una instalación distinta no prueba que la del proyecto esté al día.
- Si el proyecto publica versiones, decide la versión antes de publicar y no publiques más de una candidata.
- Crea ramas, commits y pull requests según [Git](../../knowledge/framework/git.md).

### Documentación del cambio

- La documentación forma parte del cambio. Cuando cambien el comportamiento, las opciones, los valores por defecto, la configuración, la arquitectura o los procedimientos de instalación y publicación, actualiza en el mismo cambio todas las descripciones afectadas; corregir una no corrige las demás.

## Al terminar

Entrega: el cambio, con sus pruebas y la documentación afectada actualizadas.
Comprueba: que las pruebas y comprobaciones del proyecto pasan.
Informa: los archivos cambiados, las comprobaciones y sus resultados, la documentación actualizada o por qué no hizo falta, y cualquier regla que no se pudo cumplir y su motivo.
