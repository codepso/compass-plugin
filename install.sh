#!/bin/sh
# Instala o actualiza Codepso Compass en Claude y Codex, en macOS:
#   curl -fsSL https://raw.githubusercontent.com/codepso/compass-plugin/main/install.sh | sh
# Comprueba los requisitos, pregunta antes de instalar lo que falte y ejecuta install.py.

BASE=https://raw.githubusercontent.com/codepso/compass-plugin/main
GUIDE=https://github.com/codepso/compass-plugin/blob/main/docs/resources/guides/installation/requirements.md

fail() {
    printf 'Error: %s\n' "$1" >&2
    exit 1
}

# La entrada es el propio script: se pregunta por la terminal. Sin terminal, la respuesta es no.
ask() {
    (: </dev/tty) 2>/dev/null || return 1
    printf '%s (s/n) ' "$1" >/dev/tty
    read -r answer </dev/tty || return 1
    case $answer in
        s | S | si | Si | SI | sí | Sí | SÍ | y | Y | yes) return 0 ;;
        *) return 1 ;;
    esac
}

# Sin las herramientas de desarrollo, git y python3 solo abren un aviso.
works() {
    path=$(command -v "$1") || return 1
    case $path in
        /usr/bin/*) xcode-select -p >/dev/null 2>&1 ;;
    esac
}

has_git() { works git; }
has_python() { works python3 && python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; }

find_missing() {
    missing=
    has_git || missing="$missing git"
    has_python || missing="$missing python"
    command -v gh >/dev/null 2>&1 || missing="$missing gh"
    missing=${missing# }
}

names() {
    for item in $missing; do
        case $item in
            git) echo '- Git' ;;
            python) echo '- Python 3.10 o posterior' ;;
            gh) echo '- GitHub CLI' ;;
        esac
    done
}

install_missing() {
    echo 'Compass necesita estos programas, que faltan o son antiguos:'
    names
    command -v brew >/dev/null 2>&1 || fail "instálalos con la guía y repite: $GUIDE"
    echo "Se instalarán con: brew install $missing"
    ask '¿Los instalo?' || fail "faltan requisitos y no se instaló nada. Guía: $GUIDE"
    # shellcheck disable=SC2086
    brew install $missing </dev/null || fail "no se pudieron instalar los requisitos. Guía: $GUIDE"
    hash -r
    find_missing
    [ -z "$missing" ] || fail "después de instalar, todavía falta:
$(names)
Abre otra terminal y repite. Guía: $GUIDE"
}

start_session() {
    gh auth token >/dev/null 2>&1 && return
    echo 'GitHub CLI no tiene una sesión iniciada, y Compass la necesita.'
    if ask '¿La inicias ahora en el navegador?'; then
        gh auth login --hostname github.com --git-protocol https --web </dev/tty
    fi
    gh auth token >/dev/null 2>&1 || fail 'falta iniciar la sesión de GitHub. Ejecuta gh auth login y repite.'
}

main() {
    find_missing
    [ -z "$missing" ] || install_missing
    start_session
    folder=$(mktemp -d) || fail 'no se pudo crear una carpeta temporal.'
    trap 'rm -rf "$folder"' EXIT
    curl -fsSL "$BASE/install.py" -o "$folder/install.py" || fail 'no se pudo descargar el instalador. Revisa tu conexión y repite.'
    python3 -I "$folder/install.py" </dev/null
}

# Todo se ejecuta aquí, al final: una descarga cortada no hace nada.
main
