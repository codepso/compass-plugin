# Requirements

Lo que necesitas tener instalado para usar Codepso Compass. Ve solo a lo que te falte; después sigue con [Compass](compass.md).

- [Git](#git) — obligatorio. Guarda el avance de tu trabajo. Cada proyecto debe ser un repositorio de git.
- [Python 3.10 o posterior](#python) — obligatorio. Compass lo usa para crear y comprobar archivos.
- [GitHub CLI](#github-cli) — obligatorio. Compass abre los pull requests con ella y comprueba si se fusionaron.

## Git

### Comprobar

```bash
git --version
```

Si ves un número de versión, ya lo tienes: pasa a [configurar tu nombre](#configurar-tu-nombre).

### Instalar

<details>
<summary>Windows</summary>

```bash
winget install --id Git.Git -e --source winget
```
</details>

<details>
<summary>macOS</summary>

```bash
brew install git
```
</details>

<details>
<summary>Linux (Ubuntu o Debian)</summary>

```bash
sudo apt update && sudo apt install git
```
</details>

### Configurar tu nombre

Compass registra quién crea cada trabajo con el nombre que tienes en Git. Comprueba si ya está:

```bash
git config user.name
```

Si no aparece nada, escríbelo:

```bash
git config --global user.name "Ana Pérez"
```

```bash
git config --global user.email "ana@example.com"
```

### Crear el repositorio del proyecto

Compass trabaja en la carpeta que tiene `.git`, la raíz del repositorio. Si clonaste el proyecto, ya lo tienes. Si es un proyecto nuevo, créalo en su carpeta:

```bash
git init
```

El repositorio en GitHub puede crearse después. Mientras tanto, Compass guarda el avance con commits solo en tu equipo, sin push ni pull requests.

Cuando se cree el repositorio en GitHub, agrégalo como remoto:

```bash
git remote add origin <dirección del repositorio>
```

En la siguiente phase, Compass te muestra los commits sin subir y te propone subirlos. Desde entonces trabaja con GitHub como siempre.

## Python

### Comprobar

En Windows:

```bash
python --version
```

En macOS y Linux:

```bash
python3 --version
```

Si la versión es 3.10 o posterior, ya lo tienes.

### Instalar

<details>
<summary>Windows</summary>

```bash
winget install --id Python.Python.3.12 -e
```
</details>

<details>
<summary>macOS</summary>

```bash
brew install python@3.12
```
</details>

<details>
<summary>Linux (Ubuntu o Debian)</summary>

```bash
sudo apt update && sudo apt install python3
```
</details>

## GitHub CLI

Es obligatoria, con la sesión iniciada. Si falta, Compass se detiene y te enlaza esta guía.

### Comprobar

```bash
gh --version
```

### Instalar

<details>
<summary>Windows</summary>

```bash
winget install --id GitHub.cli
```
</details>

<details>
<summary>macOS</summary>

```bash
brew install gh
```
</details>

En Linux, sigue la [guía de GitHub CLI](https://github.com/cli/cli/blob/trunk/docs/install_linux.md).

### Iniciar sesión

```bash
gh auth login
```
