@echo off
start "Backend" /min "%~dp0backend\run_backend.bat"
start "Frontend" /min "%~dp0frontend\run_frontend.bat"
