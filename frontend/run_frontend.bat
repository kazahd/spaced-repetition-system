@echo off
cd /d "%~dp0"

if not exist "node_modules" (
    echo Frontend packages are missing.
    echo Run npm.cmd --prefix .\frontend install from the project folder first.
    pause
    exit /b 1
)

call npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort --open
pause
