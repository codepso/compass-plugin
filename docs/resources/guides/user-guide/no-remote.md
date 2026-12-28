# Trabajar antes de tener el repositorio en GitHub

A veces el trabajo empieza antes de que exista el repositorio en GitHub. Por ejemplo, el equipo trabaja dos días en el proyecto y recién al tercero DevOps crea el repositorio. Compass funciona en ese caso: guarda el avance en tu equipo y, cuando llega el repositorio, te propone subirlo.

## Qué necesitas igual

Aunque el repositorio no esté en GitHub, sí necesitas:

- Que el proyecto sea un repositorio de git. Si no lo es, ejecuta `git init` en su carpeta.
- GitHub CLI con la sesión iniciada, como en cualquier proyecto. La guía [Requirements](../installation/requirements.md) explica cómo.

## Los tres días

```mermaid
flowchart LR
    subgraph D1["Días 1 y 2: solo en tu equipo"]
        A["git init"] --> B["Los stages guardan<br>commits locales"]
    end
    subgraph D3["Día 3: llega el repositorio"]
        C["DevOps crea el<br>repositorio en GitHub"] --> E["git remote add origin"]
        E --> F["Compass muestra<br>los commits sin subir"]
        F --> G["Apruebas el push"]
    end
    subgraph D4["Desde entonces"]
        H["Ramas, pull requests<br>y push como siempre"]
    end
    B --> C
    G --> H
```

## Días 1 y 2: el repositorio solo está en tu equipo

Compass detecta que el repositorio no tiene remoto y trabaja así:

- **Commits sin push.** Cada stage guarda su commit, pero no intenta subirlo. Al terminar, Compass te avisa: «El commit quedó solo en este equipo: el repositorio todavía no tiene remoto».
- **Sin preguntar por la rama.** Al programar, trabaja en la rama actual, que después de `git init` suele ser `main`. No ofrece pull request, porque todavía no hay dónde abrirlo.
- **Sin buscar cambios de otros.** Solo revisa que no haya cambios sin commit.
- **La comprobación usa los commits.** Basta con que el trabajo esté en commits para comprobar una release.

El resto funciona igual: las phases, las aprobaciones y la documentación.

## Día 3: llega el repositorio de GitHub

Cuando DevOps crea el repositorio, agrégalo como remoto en la carpeta del proyecto:

```bash
git remote add origin <dirección del repositorio>
```

En la siguiente phase, Compass ve los commits que todavía no están en GitHub y te los muestra. Por ejemplo: «La rama `main` tiene 12 commits sin subir a GitHub. ¿Los subo con `git push -u origin main`?».

Con tu aprobación, sube todo el trabajo de los días anteriores y deja la rama enlazada con GitHub. Sin tu aprobación, no continúa.

## Desde entonces

Compass trabaja con GitHub como en cualquier proyecto: sube cada commit de planificación, pregunta por la rama al programar y ofrece los pull requests. Lo explica [Hacer un trabajo grande](full-change.md#las-ramas-y-los-pull-requests).

Si en algún momento vuelves a tener commits sin subir, Compass te los muestra al empezar la siguiente phase y te propone subirlos.

## Lo que no se admite

Por ahora, Compass solo admite repositorios en GitHub. Si el remoto `origin` apunta a otro servidor, como GitLab, Compass se detiene: mira [Si Compass se detiene](troubleshooting.md).
