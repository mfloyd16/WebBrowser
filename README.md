Hi this is my web browser.

Simple Python Web Browser
-------------------------

This folder contains a small, minimal web browser implemented in Python using
PySide6 and Qt WebEngine.

Files added:
- `browser.py` — minimal browser GUI with back, forward, reload, home and an address bar.
- `requirements.txt` — Python dependency (PySide6).

Quick start (Windows PowerShell):

```powershell
# optional: create and activate a venv
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt

# run the browser
python browser.py
```

Notes:
- If the WebEngine components are missing, install `PySide6` (the requirements file does this).
- The browser is intentionally minimal — consider this a starting point for adding tabs, bookmarks, or preferences.

One-click run scripts
----------------------

Two helper scripts were added so you can start the browser with one command. Both will use the project's `.venv` python if it exists, and otherwise call the system `python` from PATH.

PowerShell (recommended):

```powershell
.\WebBrowser\run_browser.ps1
```

Batch (double-click or from cmd):

```cmd
.\WebBrowser\run_browser.bat
```

VS Code debug configuration
--------------------------

A debug configuration was added at `.vscode/launch.json` named "Python: Run WebBrowser". To use it:

1. Select the workspace interpreter to the `.venv` (Command Palette -> Python: Select Interpreter -> choose `.venv`).
2. Open the Run and Debug view and pick "Python: Run WebBrowser".
3. Start debugging (F5) — the app will run in the integrated terminal so you can see any console messages.

