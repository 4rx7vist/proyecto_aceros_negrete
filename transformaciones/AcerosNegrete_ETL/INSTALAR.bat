@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 goto fallback
py -3 -m pip install "tkinterdnd2==0.4.3"
if errorlevel 1 goto failed
goto done
:fallback
python -m pip install "tkinterdnd2==0.4.3"
if errorlevel 1 goto failed
:done
echo Instalacion correcta. Abra ABRIR_ACTUALIZADOR.bat.
pause
exit /b 0
:failed
echo No se pudo instalar el soporte de arrastrar archivos. Revise Python y la conexion.
pause
exit /b 1
