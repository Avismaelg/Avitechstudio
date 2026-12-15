@echo off
cd /d "%~dp0"
where py >nul 2>&1
if errorlevel 1 (
  echo Instala Python 3.11 o 3.12 desde https://www.python.org/downloads/ y vuelve a ejecutar.
  pause
  exit /b 1
)
py -3 -m venv .venv
if errorlevel 1 goto fail
.venv\Scripts\python.exe -m pip install -r requirements.txt
if errorlevel 1 goto fail
echo Instalacion completada. Abre iniciar.bat.
pause
exit /b 0
:fail
echo Error de instalacion. Revisa la conexion y Python.
pause
exit /b 1
