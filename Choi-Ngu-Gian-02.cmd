@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
    python game02\launch.py
) else (
    py -3 game02\launch.py
)
if errorlevel 1 pause
