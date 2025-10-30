#!/usr/bin/env pwsh
# Run browser.py using the workspace .venv python if present, otherwise fall back to system python.
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Definition
$venvPy = Join-Path $scriptDir '..\.venv\Scripts\python.exe'
$browserPy = Join-Path $scriptDir 'browser.py'

if (Test-Path $venvPy) {
    Write-Host "Using venv python: $venvPy"
    & $venvPy $browserPy
} else {
    Write-Host "Using system 'python' from PATH"
    python $browserPy
}
