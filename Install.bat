@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" goto deps
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3.12 -m venv .venv
if not errorlevel 1 goto deps
:fallback
python -m venv .venv
if errorlevel 1 goto fail
:deps
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto fail
echo Installed. Open Launch.bat.
pause
exit /b 0
:fail
echo Install Python 3.12 with PATH enabled and check internet.
pause
exit /b 1
