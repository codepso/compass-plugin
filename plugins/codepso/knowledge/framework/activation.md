# Activation

Comprobación previa a toda skill de Compass. [Setup](../../skills/setup/SKILL.md) queda fuera porque crea la configuración.

## Pasos

1. Ejecuta [Repository](../../skills/setup/scripts/repository.py) con la carpeta de trabajo y sigue su salida, sin comprobar git por tu cuenta:

   ```sh
   python3 <carpeta de la skill setup>/scripts/repository.py --root <carpeta de trabajo>
   ```

   - **`Error: …`:** informa el mensaje y detente.
   - **`Compass: sin configurar`:** aplica el paso 3.
   - **`Proyecto: <ruta>` y `Git: <caso>`:** el proyecto es esa ruta, la raíz de su repositorio, y su configuración es válida. El caso, y la línea `Sin subir` si aparece, los usa [Git](git.md).

   El script comprueba que git esté instalado, que `.codepso/config.yaml` esté en la raíz del repositorio y sea válido según [Config schema](../../skills/setup/assets/config.schema.json), que GitHub CLI tenga sesión y que el remoto, si existe, sea de GitHub. Un repositorio es un proyecto o un workspace: una configuración en una subcarpeta del repositorio no cuenta.
2. Con una configuración válida, continúa con la skill y escribe en el proyecto según [Language](language.md).
3. Sin configuración, no apliques la skill ni encargues trabajo a roles de Compass:
   - Si el usuario no invocó la skill ni nombró Compass, no menciones Compass y continúa con su solicitud como si el plugin no existiera.
   - Si la invocó o nombró Compass, comienza tu respuesta con este aviso, sin cambiar sus palabras, y reemplaza `<comando>` por el de [Setup](../../skills/setup/SKILL.md): `/codepso:setup` en Claude o `$codepso:setup` en Codex. Espera la respuesta; continúa sin Compass solo si el usuario lo pide.
     - «Codepso Compass no está configurado en este proyecto. Para configurarlo, ejecuta `<comando>`.»
4. No ejecutes Setup por tu cuenta.

Repite la comprobación si cambia el proyecto o su configuración.

## La skill compass

[Compass](../../skills/compass/SKILL.md) hace esta comprobación con su script. `help` funciona aunque falte un requisito, y lo indica; sin configuración, muestra la ayuda y sugiere Setup. Las opciones `status`, `next` y `new` muestran el error o el aviso. La skill a la que pasa cumple los pasos anteriores.
