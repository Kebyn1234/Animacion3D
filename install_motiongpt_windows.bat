@echo off
chcp 65001 >nul
echo 🚀 INSTALADOR AUTOMÁTICO DE MOTIONGPT PARA WINDOWS
echo =====================================================

REM Verificar si Python está instalado
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python no está instalado. 
    echo 📥 Descarga Python desde: https://www.python.org/downloads/
    echo ⚠️ Asegúrate de marcar "Add Python to PATH" durante la instalación
    pause
    exit /b 1
)

REM Verificar si pip está instalado
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip no está instalado.
    echo 📥 Reinstala Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Verificar si Git está instalado
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git no está instalado.
    echo 📥 Descarga Git desde: https://git-scm.com/download/win
    echo ⚠️ Reinicia la terminal después de instalar Git
    pause
    exit /b 1
)

echo ✅ Dependencias básicas verificadas
echo.

REM Crear directorio de trabajo
if not exist "motiongpt_workspace" mkdir motiongpt_workspace
cd motiongpt_workspace

echo 📦 Clonando MotionGPT desde GitHub...

REM Clonar el repositorio
if exist "MotionGPT" (
    echo ⚠️ MotionGPT ya existe. Actualizando...
    cd MotionGPT
    git pull origin main
    cd ..
) else (
    git clone https://github.com/OpenMotionLab/MotionGPT.git
    if %errorlevel% neq 0 (
        echo ❌ Error clonando MotionGPT
        pause
        exit /b 1
    )
)

echo ✅ MotionGPT clonado correctamente
echo.

REM Entrar al directorio
cd MotionGPT

echo 📦 Instalando dependencias de Python...

REM Crear entorno virtual
echo 🐍 Creando entorno virtual...
python -m venv venv_motiongpt
if %errorlevel% neq 0 (
    echo ❌ Error creando entorno virtual
    pause
    exit /b 1
)

REM Activar entorno virtual
call venv_motiongpt\Scripts\activate.bat
echo ✅ Entorno virtual activado

REM Actualizar pip
python -m pip install --upgrade pip

REM Instalar PyTorch para Windows
echo 🔥 Instalando PyTorch para Windows...
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

REM Verificar si hay GPU NVIDIA disponible
python -c "import torch; print('🎮 CUDA disponible:', torch.cuda.is_available())" 2>nul
if %errorlevel% equ 0 (
    echo 💡 Si tienes GPU NVIDIA, puedes instalar la versión CUDA:
    echo    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
)

REM Instalar dependencias desde requirements.txt si existe
if exist "requirements.txt" (
    echo 📋 Instalando desde requirements.txt...
    pip install -r requirements.txt
) else (
    echo 📋 Instalando dependencias manualmente...
    REM Dependencias principales de MotionGPT
    pip install numpy scipy matplotlib
    pip install transformers diffusers accelerate
    pip install omegaconf hydra-core
    pip install einops rich tqdm
    pip install opencv-python Pillow
    pip install trimesh smplx
    pip install requests urllib3
    pip install scikit-learn pandas
)

REM Instalar dependencias adicionales para nuestro sistema
echo 🔧 Instalando dependencias adicionales...
pip install matplotlib scipy numpy requests pathlib2

REM Verificar instalación
echo 🔍 Verificando instalación...
echo.

python -c "
import sys
print('🐍 Python:', sys.version)
try:
    import torch
    print('✅ PyTorch:', torch.__version__)
    print('🎮 CUDA disponible:', torch.cuda.is_available())
    if torch.cuda.is_available():
        print('🚀 GPU detectada:', torch.cuda.get_device_name(0))
except ImportError:
    print('❌ PyTorch no disponible')

try:
    import numpy as np
    print('✅ NumPy:', np.__version__)
except ImportError:
    print('❌ NumPy no disponible')

try:
    import matplotlib
    print('✅ Matplotlib:', matplotlib.__version__)
except ImportError:
    print('❌ Matplotlib no disponible')

try:
    import transformers
    print('✅ Transformers:', transformers.__version__)
except ImportError:
    print('⚠️ Transformers no disponible')

try:
    import omegaconf
    print('✅ OmegaConf disponible')
except ImportError:
    print('⚠️ OmegaConf no disponible')

print('🎉 Verificación completada')
"

if %errorlevel% equ 0 (
    echo.
    echo ✅ MotionGPT instalado correctamente en Windows
    echo.
    echo 🎯 PRÓXIMOS PASOS:
    echo 1. Activa el entorno virtual: motiongpt_workspace\MotionGPT\venv_motiongpt\Scripts\activate.bat
    echo 2. Ejecuta el demo: python demo_motiongpt.py
    echo 3. O usa el sistema integrado: python motion_gpt_integration.py
    echo.
    echo 📁 Ubicación: %cd%
    echo.
    echo 💡 CONSEJOS PARA WINDOWS:
    echo • Usa PowerShell o Command Prompt como administrador
    echo • Si tienes GPU NVIDIA, considera instalar CUDA toolkit
    echo • Mantén Windows Defender actualizado pero agrega excepciones si es necesario
) else (
    echo ❌ Error en la verificación de la instalación
    pause
    exit /b 1
)

echo.
echo 🎉 ¡Instalación completada exitosamente!
echo 📝 Presiona cualquier tecla para continuar...
pause >nul
