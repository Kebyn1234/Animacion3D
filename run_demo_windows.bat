@echo off
chcp 65001 >nul
echo 🎮 EJECUTANDO DEMO MOTIONGPT + MINECRAFT
echo ========================================

REM Verificar si estamos en el directorio correcto
if not exist "motion_gpt_integration.py" (
    echo ❌ No se encuentra motion_gpt_integration.py
    echo 💡 Asegúrate de estar en el directorio correcto
    echo 📁 Directorio actual: %cd%
    pause
    exit /b 1
)

REM Verificar si existe el entorno virtual
if exist "motiongpt_workspace\MotionGPT\venv_motiongpt\Scripts\activate.bat" (
    echo 🐍 Activando entorno virtual...
    call motiongpt_workspace\MotionGPT\venv_motiongpt\Scripts\activate.bat
    echo ✅ Entorno virtual activado
) else (
    echo ⚠️ Entorno virtual no encontrado, usando Python del sistema
)

REM Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python no disponible
    echo 💡 Ejecuta primero: install_motiongpt_windows.bat
    pause
    exit /b 1
)

echo 🚀 Iniciando demo completo...
echo.

REM Ejecutar el demo
python demo_motiongpt.py

if %errorlevel% equ 0 (
    echo.
    echo ✅ Demo completado exitosamente
    echo 📁 Revisa las carpetas:
    echo   • animations_motiongpt\
    echo   • demo_results\
) else (
    echo.
    echo ❌ Error ejecutando el demo
    echo 💡 Verifica que todas las dependencias estén instaladas
)

echo.
echo 📝 Presiona cualquier tecla para salir...
pause >nul
