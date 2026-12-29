# Readme template

Usa este formato para el `README.md` de la raíz. Toma como guía [Standard Readme](https://github.com/RichardLitt/standard-readme/blob/main/spec.md), sin seguirlo al pie de la letra: las secciones van en este orden, las opcionales se omiten si no aportan y los títulos se traducen al idioma del README. Una sección puede limitarse a enlazar su guía en `docs/resources/guides/`, como `installation.md`, en lugar de repetirla.

| Sección | Obligatoria | Reglas |
| --- | --- | --- |
| Título | Sí | Coincide con el nombre del repositorio, de la carpeta y del paquete. Si no coincide, añade ese nombre en cursiva entre paréntesis y explica la diferencia en la descripción larga. |
| Banner | No | Sin título, justo después del título y con una imagen del propio repositorio. |
| Badges | No | Sin título, uno por línea. |
| Descripción corta | Sí | Sin título, en su propia línea, menos de 120 caracteres y sin empezar por `> `. Igual a la descripción del paquete y a la de GitHub. |
| Descripción larga | No | Sin título. |
| Tabla de contenidos | Si el README tiene 100 líneas o más | Enlaza todas las secciones `##` a partir de la siguiente. |
| Seguridad | No | Aquí solo si conviene destacarla. Si no, va entre las secciones adicionales. |
| Contexto | No | Motivación, dependencias conceptuales y origen de las ideas. |
| Instalación | Sí, salvo en un repositorio solo de documentación | Un bloque de código para instalar, o el enlace a su guía. Subsección `Dependencias` si hay que instalar algo a mano y no hay guía. |
| Uso | Sí, salvo en un repositorio solo de documentación | Un bloque de código con el uso habitual, o el enlace a su guía. Sin guía: subsección `CLI` si tiene línea de comandos y, si se importa, la importación y el uso. |
| Secciones adicionales | No | Cada una con su propio título. |
| API | No | Funciones y objetos exportados, o un enlace a su documentación. |
| Mantenedores | No | Cada persona con una forma de contacto. |
| Agradecimientos | No | |
| Contribuir | Sí | Dónde hacer preguntas, si se aceptan pull requests y qué requisitos hay para contribuir. |
| Licencia | Sí | Última sección. Identificador SPDX, o `UNLICENSED`, propietario y enlace al archivo de licencia. |

Si el README ya existe, conserva su idioma y lo que ya está escrito.

````markdown
# <Nombre del proyecto>

<Descripción corta.>

<Descripción larga.>

## Instalación

```bash
<comando de instalación>
```

## Uso

```bash
<comando de uso habitual>
```

## Contribuir

<Dónde hacer preguntas, si se aceptan pull requests y qué requisitos hay.>

## Licencia

<Identificador SPDX> © <Propietario>. Ver [LICENSE](LICENSE).
````
