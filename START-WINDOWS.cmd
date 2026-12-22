@echo off
cd /d "%~dp0"
where py >nul 2>nul
if not errorlevel 1 (
  py -3 preview.py
) else (
  python preview.py
)
if errorlevel 1 (
  echo Check that Python 3 is installed and port 8000 is free.
  pause
)
