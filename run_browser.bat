@echo off
rem Run browser.py using the workspace .venv python if present, otherwise fall back to system python.
setlocal
set "SCRIPT_DIR=%~dp0"
set "PARENT=%SCRIPT_DIR%.."
set "VENV_PY=%PARENT%\.venv\Scripts\python.exe"
if exist "%VENV_PY%" (
    "%VENV_PY%" "%SCRIPT_DIR%browser.py"
) else (
    python "%SCRIPT_DIR%browser.py"
)
endlocal
