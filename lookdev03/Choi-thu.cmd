@echo off
setlocal
where py >nul 2>&1
if errorlevel 1 (
    python -B "%~dp0launch.py" %*
) else (
    py -3 -B "%~dp0launch.py" %*
)
if errorlevel 1 pause
