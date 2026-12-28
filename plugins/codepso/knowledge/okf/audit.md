# Audit

Los cambios en el código hechos sin Compass no se pueden impedir, solo detectar. [OKF audit](../../skills/okf-audit/SKILL.md) compara la documentación con el código que cambió desde la última auditoría y, con la decisión del usuario, corrige la documentación o registra la deuda. Nunca cambia el código.

## Dónde funciona

| Dónde se ejecuta | Qué código revisa | Contra qué documentación |
| --- | --- | --- |
| Un proyecto | El del proyecto | Su `docs/knowledge/` |
| Un [workspace](directory-structure/workspace.md) | El de cada proyecto `Migrado` que está clonado en `projects/`; los no clonados se omiten con un aviso | El `docs/knowledge/` del workspace |
| Un proyecto migrado | Ninguno: se detiene y pide auditar desde el workspace | — |

Un proyecto sin migrar dentro de un workspace se audita desde su propia carpeta, porque su documentación sigue ahí.

## Qué archivos se revisan

`audit.py files` lista, por proyecto, los archivos que cambiaron desde su base, con commit o sin él. No cuenta `docs/` ni `.codepso/audit.yml`, así que el commit de la propia auditoría no aparece en la siguiente.

La base es:

- **El commit de la última auditoría**, guardado en `.codepso/audit.yml`.
- **En la primera auditoría de un proyecto:** el último commit que cambió su `docs/knowledge/`, porque en ese momento la documentación estaba al día.
- **En la primera auditoría de un workspace:** para cada proyecto, su último commit hasta la fecha del último commit del workspace que cambió su `docs/knowledge/`. Si el proyecto no tiene commits anteriores, se revisan todos sus archivos.

## `.codepso/audit.yml`

Guarda el commit revisado de cada proyecto. Solo lo escribe `audit.py save`, al cerrar la auditoría; nadie lo edita a mano. En un proyecto sin workspace, la clave es el nombre de su carpeta.

```yaml
schema_version: 1
projects:
  backend: 3f2a1c9e8b7d6a5f4e3d2c1b0a9f8e7d6c5b4a39
```

Si la auditoría se interrumpe antes de `save`, el archivo no cambia y la próxima auditoría revisa los mismos archivos.

## Ejemplo

En el workspace `recompensas-ws`, la feature Puntos dice: «El canje por PayPal requiere al menos 1000 puntos». Alguien cambió a mano `app/services/redeem.py` en backend para usar 1200. La auditoría lista:

```text
backend: base 3f2a1c9, la última auditoría
  app/services/redeem.py
aviso: admin: no está clonado en projects/admin; se omite
Archivos por revisar: 1
```

El agente lee `app/services/redeem.py`, lo compara con la feature y muestra: «La regla dice 1000 puntos y el código usa 1200 (`app/services/redeem.py`)». El usuario elige:

- **El código:** la regla de Puntos pasa a 1200 puntos.
- **La documentación:** Puntos no cambia, y `docs/knowledge/debt.md` recibe bajo `## Puntos` la línea «Corregir el canje por PayPal para que requiera 1000 puntos, para que el código cumpla la regla».

Al terminar, `audit.py save` guarda el commit actual de backend, y un solo commit reúne la feature, la deuda y `audit.yml`.
