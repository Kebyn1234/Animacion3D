@echo off
chcp 65001 >nul
echo ⚡ EJECUTANDO SISTEMA BÁSICO MOTIONGPT
echo =====================================

REM Verificar archivos
if not exist "motion_gpt_integration.py" (
    echo ❌ No se encuentra motion_gpt_integration.py
    pause
    exit /b 1
)

REM Activar entorno virtual si existe
if exist "motiongpt_workspace\MotionGPT\venv_motiongpt\Scripts\activate.bat" (
    echo 🐍 Activando entorno virtual...
    call motiongpt_workspace\MotionGPT\venv_motiongpt\Scripts\activate.bat
)

echo 🚀 Ejecutando sistema básico...
echo.

python motion_gpt_integration.py

echo.
echo 📝 Presiona cualquier tecla para salir...
pause >nul
