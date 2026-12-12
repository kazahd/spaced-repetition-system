@echo off
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Python environment is missing.
    echo Run the setup commands from README.md first.
    pause
    exit /b 1
)

"venv\Scripts\python.exe" -m uvicorn app.main:app --reload --port 8001
pause
