# Deshabilitar y habilitar Itaka

Itaka funciona en un proyecto solo si existe la carpeta `.itaka/`. Sin ella, ni sus skills ni sus reglas se aplican.

Los documentos de `docs/` y las reglas del proyecto, en `docs/rules.md`, son tuyos: se usan con o sin Itaka.

## Deshabilitar

Borra la carpeta:

```bash
rm -r .itaka
```

Abre una sesión nueva del agente, porque la actual ya leyó las reglas.

## Volver a habilitar

Ejecuta `/itaka:setup`. Crea otra vez `.itaka/` y no cambia `docs/rules.md`. Si tenías una configuración especial, revísala en [config.yaml](configuration.md).

## Usar Itaka solo en tu equipo

Si las demás personas del proyecto no usan Itaka, saca la carpeta de GitHub. Hazlo una sola vez:

1. Agrega esta línea al `.gitignore`:

   ```text
   .itaka/
   ```

2. Deja de seguir la carpeta, sin borrarla de tu equipo:

   ```bash
   git rm -r --cached .itaka
   ```

3. Haz un commit y súbelo.

Tú sigues usando Itaka. A los demás se les borra la carpeta cuando actualizan el proyecto.

## En un workspace

No borres `.itaka/` ni la saques de GitHub en un [workspace](workspace.md) ni en sus proyectos: guarda la conexión entre ellos, y Setup no la recupera.
