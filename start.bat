@echo off
rem Double-click to open the web app in your browser. Close this window to stop it.
cd /d "%~dp0"
venv\Scripts\python.exe server.py
pause
