
$ErrorActionPreference = "Stop"

$VERSION = "1.0.0-pre"
$REPO = "acdr-code/Sec-Script"
$TAG = "v$VERSION"

$TEMP_DIR = Join-Path $env:TEMP ([guid]::NewGuid().ToString())

function Stop-Installer {
    param([string]$Message)

    Write-Host ""
    Write-Host "Installation failed: $Message" -ForegroundColor Red

    if (-not $env:CI) {
        Read-Host "Press Enter to exit"
    }

    exit 1
}

try {
    Write-Host "================================"
    Write-Host "       SecScript Installer"
    Write-Host "================================"
    Write-Host "Version: $VERSION"
    Write-Host ""

    New-Item -ItemType Directory -Path $TEMP_DIR -Force | Out-Null

    # Check winget
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        throw "winget is required. Install Microsoft App Installer first."
    }

    # Detect Python
    $PythonCommand = Get-Command py -ErrorAction SilentlyContinue

    if (-not $PythonCommand) {
        Write-Host "[1/4] Installing Python..."

        winget install --id Python.Python.3.12 `
            --exact `
            --scope user `
            --silent `
            --accept-package-agreements `
            --accept-source-agreements

        if ($LASTEXITCODE -ne 0) {
            throw "Failed to install Python."
        }

        # Refresh PATH
        $MachinePath = [Environment]::GetEnvironmentVariable("Path", "Machine")
        $UserPath = [Environment]::GetEnvironmentVariable("Path", "User")

        $env:Path = "$MachinePath;$UserPath"

        $PythonCommand = Get-Command py -ErrorAction SilentlyContinue

        if (-not $PythonCommand) {
            throw "Python was installed, but the Python launcher is unavailable. Restart PowerShell and run the installer again."
        }
    }

    # Verify Python version
    py -3 -c "import sys; assert sys.version_info >= (3, 10), 'Python 3.10 or newer is required.'"

    if ($LASTEXITCODE -ne 0) {
        throw "Python 3.10 or newer is required."
    }

    # Install pipx using the same Python launcher
    Write-Host "[2/4] Preparing pipx..."

    py -3 -m pip install --user --upgrade pipx

    if ($LASTEXITCODE -ne 0) {
        throw "Failed to install pipx."
    }

    # Verify pipx
    py -3 -m pipx --version

    if ($LASTEXITCODE -ne 0) {
        throw "pipx installation could not be verified."
    }

    # Download SecScript
    Write-Host "[3/4] Downloading SecScript..."

    $DOWNLOAD_URL = "https://github.com/$REPO/archive/refs/tags/$TAG.zip"
    $ZIP_PATH = Join-Path $TEMP_DIR "secscript.zip"

    Invoke-WebRequest -Uri $DOWNLOAD_URL -OutFile $ZIP_PATH

    if (-not (Test-Path $ZIP_PATH)) {
        throw "SecScript archive download failed."
    }

    # Extract source
    Expand-Archive -Path $ZIP_PATH -DestinationPath $TEMP_DIR -Force

    $PROJECT_DIR = Join-Path $TEMP_DIR "Sec-Script-$VERSION"

    if (-not (Test-Path (Join-Path $PROJECT_DIR "pyproject.toml"))) {
        throw "Invalid SecScript release archive."
    }

    # Install SecScript
    Write-Host "[4/4] Installing SecScript..."

    py -3 -m pipx install $PROJECT_DIR --force

    if ($LASTEXITCODE -ne 0) {
        throw "Failed to install SecScript through pipx."
    }

    # Configure PATH
    py -3 -m pipx ensurepath

    if ($LASTEXITCODE -ne 0) {
        throw "Failed to configure pipx PATH."
    }

    # Get pipx executable directory from the same Python
    $PIPX_BIN = (py -3 -m pipx environment --value PIPX_BIN_DIR | Out-String).Trim()

    if ($LASTEXITCODE -ne 0 -or -not $PIPX_BIN) {
        throw "Could not determine pipx executable directory."
    }

    if (-not (Test-Path $PIPX_BIN)) {
        throw "pipx executable directory does not exist: $PIPX_BIN"
    }

    # Update current process PATH
    if ($env:Path -notlike "*$PIPX_BIN*") {
        $env:Path += ";$PIPX_BIN"
    }

    # Verify SecScript CLI
    if (-not (Get-Command seclang -ErrorAction SilentlyContinue)) {
        throw "SecScript was installed, but seclang is not available in PATH."
    }

    Write-Host ""
    Write-Host "================================"
    Write-Host "SecScript $VERSION installed!"
    Write-Host "================================" -ForegroundColor Green

    seclang --help

    if ($LASTEXITCODE -ne 0) {
        throw "SecScript was installed, but its CLI test failed."
    }
}
catch {
    Stop-Installer $_.Exception.Message
}
finally {
    if (Test-Path $TEMP_DIR) {
        Remove-Item $TEMP_DIR -Recurse -Force -ErrorAction SilentlyContinue
    }
}

if (-not $env:CI) {
    Read-Host "Press Enter to exit"
}
