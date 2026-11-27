@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto python
py -3 "%~dp0actualizar.py"
if errorlevel 1 pause
exit /b
:python
where python >nul 2>nul
if errorlevel 1 goto missing
python "%~dp0actualizar.py"
if errorlevel 1 pause
exit /b
:missing
echo Instale Python 3 para Windows, incluyendo Tcl/Tk, y vuelva a intentar.
pause
exit /b 1
