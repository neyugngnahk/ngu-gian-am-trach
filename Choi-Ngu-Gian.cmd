@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
    python game\launch.py
) else (
    py -3 game\launch.py
)
if errorlevel 1 pause
