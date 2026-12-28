# Instala o actualiza Codepso Compass en Claude y Codex, en Windows:
#   irm https://raw.githubusercontent.com/codepso/compass-plugin/main/install.ps1 | iex
# Comprueba los requisitos, pregunta antes de instalar lo que falte y ejecuta install.py.
# No usa exit: cerraría la ventana de quien pega la línea.

function Install-Compass {
    $base = 'https://raw.githubusercontent.com/codepso/compass-plugin/main'
    $guide = 'https://github.com/codepso/compass-plugin/blob/main/docs/resources/guides/installation/requirements.md'
    $packages = [ordered]@{ 'Git' = 'Git.Git'; 'Python 3.10 o posterior' = 'Python.Python.3.12'; 'GitHub CLI' = 'GitHub.cli' }

    function Find-Missing {
        if (-not (Get-Command git -ErrorAction SilentlyContinue)) { 'Git' }
        # Sin Python instalado, "python" puede ser un acceso a Microsoft Store: hay que ejecutarlo.
        $python = $false
        if (Get-Command python -ErrorAction SilentlyContinue) {
            python -c 'import sys; sys.exit(sys.version_info < (3, 10))' *> $null
            $python = $LASTEXITCODE -eq 0
        }
        if (-not $python) { 'Python 3.10 o posterior' }
        if (-not (Get-Command gh -ErrorAction SilentlyContinue)) { 'GitHub CLI' }
    }

    function Test-Session {
        gh auth token *> $null
        $LASTEXITCODE -eq 0
    }

    $missing = @(Find-Missing)
    if ($missing) {
        Write-Host 'Compass necesita estos programas, que faltan o son antiguos:'
        $missing | ForEach-Object { Write-Host "- $_" }
        if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
            Write-Host "Error: instálalos con la guía y repite: $guide"
            return
        }
        if ((Read-Host '¿Los instalo con winget? (s/n)') -notmatch '^(s|si|sí)$') {
            Write-Host "Error: faltan requisitos y no se instaló nada. Guía: $guide"
            return
        }
        foreach ($name in $missing) { winget install --id $packages[$name] -e --source winget | Out-Host }
        $env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
        $missing = @(Find-Missing)
        if ($missing) {
            Write-Host "Error: todavía falta $($missing -join ', '). Abre otra ventana y repite. Guía: $guide"
            return
        }
    }

    if (-not (Test-Session)) {
        Write-Host 'GitHub CLI no tiene una sesión iniciada, y Compass la necesita.'
        if ((Read-Host '¿La inicias ahora en el navegador? (s/n)') -match '^(s|si|sí)$') {
            gh auth login --hostname github.com --git-protocol https --web | Out-Host
        }
        if (-not (Test-Session)) {
            Write-Host 'Error: falta iniciar la sesión de GitHub. Ejecuta gh auth login y repite.'
            return
        }
    }

    $file = Join-Path ([IO.Path]::GetTempPath()) "compass-$([guid]::NewGuid()).py"
    try {
        Invoke-WebRequest "$base/install.py" -OutFile $file -UseBasicParsing -ErrorAction Stop
        python -I $file
    } catch {
        Write-Host "Error: no se pudo descargar el instalador. Revisa tu conexión y repite. $_"
    } finally {
        Remove-Item $file -ErrorAction SilentlyContinue
    }
}

# Todo se ejecuta aquí, al final: una descarga cortada no hace nada.
Install-Compass
