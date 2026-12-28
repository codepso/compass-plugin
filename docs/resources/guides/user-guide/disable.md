# Deshabilitar y habilitar Compass

Compass funciona en un proyecto solo si existe la carpeta `.codepso/`. Sin ella, ni sus skills ni sus reglas se aplican.

Los documentos de `docs/` y las reglas del proyecto, en `docs/rules.md`, son tuyos: se usan con o sin Compass.

## Deshabilitar

Borra la carpeta:

```bash
rm -r .codepso
```

Abre una sesión nueva del agente, porque la actual ya leyó las reglas.

## Volver a habilitar

Ejecuta `/codepso:setup`. Crea otra vez `.codepso/` y no cambia `docs/rules.md`. Si tenías una configuración especial, revísala en [config.yaml](configuration.md).

## Usar Compass solo en tu equipo

Si las demás personas del proyecto no usan Compass, saca la carpeta de GitHub. Hazlo una sola vez:

1. Agrega esta línea al `.gitignore`:

   ```text
   .codepso/
   ```

2. Deja de seguir la carpeta, sin borrarla de tu equipo:

   ```bash
   git rm -r --cached .codepso
   ```

3. Haz un commit y súbelo.

Tú sigues usando Compass. A los demás se les borra la carpeta cuando actualizan el proyecto.

## En un workspace

No borres `.codepso/` ni la saques de GitHub en un [workspace](workspace.md) ni en sus proyectos: guarda la conexión entre ellos, y Setup no la recupera.
