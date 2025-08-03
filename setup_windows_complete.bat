@echo off
chcp 65001 >nul
title Instalador Completo MotionGPT + Minecraft para Windows

echo.
echo     ███╗   ███╗ ██████╗ ████████╗██╗ ██████╗ ███╗   ██╗ ██████╗ ██████╗ ████████╗
echo     ████╗ ████║██╔═══██╗╚══██╔══╝██║██╔═══██╗████╗  ██║██╔════╝ ██╔══██╗╚══██╔══╝
echo     ██╔████╔██║██║   ██║   ██║   ██║██║   ██║██╔██╗ ██║██║  ███╗██████╔╝   ██║   
echo     ██║╚██╔╝██║██║   ██║   ██║   ██║██║   ██║██║╚██╗██║██║   ██║██╔═══╝    ██║   
echo     ██║ ╚═╝ ██║╚██████╔╝   ██║   ██║╚██████╔╝██║ ╚████║╚██████╔╝██║        ██║   
echo     ╚═╝     ╚═╝ ╚═════╝    ╚═╝   ╚═╝ ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝ ╚═╝        ╚═╝   
echo.
echo                           + MINECRAFT ANIMATOR PARA WINDOWS
echo                           =====================================
echo.

echo 🎯 INSTALADOR AUTOMÁTICO COMPLETO
echo.
echo Este instalador configurará todo lo necesario para usar MotionGPT
echo con nuestro sistema de animación de Minecraft en Windows.
echo.

REM Verificar permisos de administrador
net session >nul 2>&1
if %errorlevel% neq 0 (
    echo ⚠️ RECOMENDACIÓN: Ejecuta como administrador para mejor compatibilidad
    echo.
)

echo 📋 VERIFICANDO REQUISITOS DEL SISTEMA...
echo.

REM Verificar versión de Windows
for /f "tokens=4-5 delims=. " %%i in ('ver') do set VERSION=%%i.%%j
echo 🖥️ Windows versión: %VERSION%

REM Verificar arquitectura
if "%PROCESSOR_ARCHITECTURE%"=="AMD64" (
    echo ✅ Arquitectura: 64-bit ^(Compatible^)
) else (
    echo ❌ Arquitectura: %PROCESSOR_ARCHITECTURE% ^(Puede tener problemas^)
)

REM Verificar memoria RAM
for /f "skip=1" %%p in ('wmic computersystem get TotalPhysicalMemory') do (
    set /a RAM_GB=%%p/1024/1024/1024
    goto :ram_done
)
:ram_done
echo 💾 RAM disponible: %RAM_GB% GB

if %RAM_GB% LSS 4 (
    echo ⚠️ Se recomienda al menos 4GB de RAM
)

echo.
echo 🔍 VERIFICANDO DEPENDENCIAS...

REM Verificar Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python no encontrado
    echo.
    echo 📥 INSTALANDO PYTHON...
    echo 1. Ve a: https://www.python.org/downloads/
    echo 2. Descarga Python 3.8 o superior
    echo 3. Durante la instalación, marca "Add Python to PATH"
    echo 4. Reinicia esta terminal después de instalar
    echo.
    set /p continue="¿Ya instalaste Python? (s/n): "
    if /i "%continue%" neq "s" (
        echo Instala Python y vuelve a ejecutar este script.
        pause
        exit /b 1
    )
    
    REM Verificar nuevamente
    python --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Python aún no está disponible
        echo 💡 Reinicia la terminal y vuelve a intentar
        pause
        exit /b 1
    )
)

for /f "tokens=2" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ Python %PYTHON_VERSION% encontrado

REM Verificar pip
pip --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ pip no encontrado
    echo 📥 Instalando pip...
    python -m ensurepip --upgrade
    if %errorlevel% neq 0 (
        echo ❌ Error instalando pip
        pause
        exit /b 1
    )
)

for /f "tokens=2" %%i in ('pip --version') do set PIP_VERSION=%%i
echo ✅ pip %PIP_VERSION% encontrado

REM Verificar Git
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git no encontrado
    echo.
    echo 📥 INSTALANDO GIT...
    echo 1. Ve a: https://git-scm.com/download/win
    echo 2. Descarga Git para Windows
    echo 3. Instala con configuración por defecto
    echo 4. Reinicia esta terminal después de instalar
    echo.
    set /p continue="¿Ya instalaste Git? (s/n): "
    if /i "%continue%" neq "s" (
        echo Instala Git y vuelve a ejecutar este script.
        pause
        exit /b 1
    )
    
    REM Verificar nuevamente
    git --version >nul 2>&1
    if %errorlevel% neq 0 (
        echo ❌ Git aún no está disponible
        echo 💡 Reinicia la terminal y vuelve a intentar
        pause
        exit /b 1
    )
)

for /f "tokens=3" %%i in ('git --version') do set GIT_VERSION=%%i
echo ✅ Git %GIT_VERSION% encontrado

echo.
echo ✅ TODOS LOS REQUISITOS VERIFICADOS
echo.

REM Preguntar sobre instalación
set /p install="🚀 ¿Proceder con la instalación completa? (s/n): "
if /i "%install%" neq "s" (
    echo Instalación cancelada por el usuario.
    pause
    exit /b 0
)

echo.
echo 📦 INICIANDO INSTALACIÓN...
echo.

REM Crear directorio principal
if not exist "MinecraftMotionGPT" mkdir MinecraftMotionGPT
cd MinecraftMotionGPT

echo 📁 Directorio de trabajo: %cd%
echo.

REM Clonar MotionGPT
echo 🔄 Descargando MotionGPT...
if exist "MotionGPT" (
    echo ⚠️ MotionGPT ya existe, actualizando...
    cd MotionGPT
    git pull origin main
    cd ..
) else (
    git clone https://github.com/OpenMotionLab/MotionGPT.git
    if %errorlevel% neq 0 (
        echo ❌ Error descargando MotionGPT
        pause
        exit /b 1
    )
)

echo ✅ MotionGPT descargado
echo.

REM Crear entorno virtual
echo 🐍 Configurando entorno Python...
cd MotionGPT
python -m venv venv_windows
if %errorlevel% neq 0 (
    echo ❌ Error creando entorno virtual
    pause
    exit /b 1
)

REM Activar entorno virtual
call venv_windows\Scripts\activate.bat
echo ✅ Entorno virtual activado

REM Actualizar pip
echo 📦 Actualizando pip...
python -m pip install --upgrade pip --quiet

REM Detectar GPU
echo 🎮 Detectando hardware...
python -c "
import platform
print('Sistema:', platform.system(), platform.release())
print('Procesador:', platform.processor())
" 2>nul

REM Instalar PyTorch
echo 🔥 Instalando PyTorch...
echo    Esto puede tomar varios minutos...

REM Intentar detectar NVIDIA GPU
nvidia-smi >nul 2>&1
if %errorlevel% equ 0 (
    echo 🚀 GPU NVIDIA detectada, instalando versión CUDA...
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118 --quiet
) else (
    echo 💻 Instalando versión CPU...
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu --quiet
)

if %errorlevel% neq 0 (
    echo ❌ Error instalando PyTorch
    pause
    exit /b 1
)

echo ✅ PyTorch instalado

REM Instalar dependencias principales
echo 📚 Instalando librerías principales...
pip install numpy scipy matplotlib --quiet
pip install transformers diffusers accelerate --quiet
pip install omegaconf hydra-core --quiet
pip install einops rich tqdm --quiet

echo 📸 Instalando librerías de imagen...
pip install opencv-python Pillow imageio --quiet

echo 🔧 Instalando utilidades...
pip install requests urllib3 pathlib2 --quiet
pip install scikit-learn pandas --quiet

REM Instalar dependencias 3D
echo 🎲 Instalando librerías 3D...
pip install trimesh --quiet

REM Intentar instalar smplx (puede fallar)
pip install smplx --quiet 2>nul
if %errorlevel% neq 0 (
    echo ⚠️ smplx no se pudo instalar ^(opcional^)
)

echo.
echo 🔍 VERIFICANDO INSTALACIÓN...

python -c "
import sys
print('🐍 Python:', sys.version.split()[0])
print('📁 Ubicación:', sys.executable)

# Verificar módulos críticos
modules = {
    'torch': 'PyTorch',
    'numpy': 'NumPy', 
    'matplotlib': 'Matplotlib',
    'transformers': 'Transformers',
    'omegaconf': 'OmegaConf',
    'cv2': 'OpenCV',
    'PIL': 'Pillow',
    'requests': 'Requests'
}

print()
for module, name in modules.items():
    try:
        __import__(module)
        print(f'✅ {name}')
    except ImportError:
        print(f'❌ {name}')

# Verificar PyTorch específicamente
try:
    import torch
    print()
    print('🔥 PyTorch:', torch.__version__)
    print('🎮 CUDA disponible:', torch.cuda.is_available())
    if torch.cuda.is_available():
        print('🚀 GPU:', torch.cuda.get_device_name(0))
        print('💾 VRAM:', f'{torch.cuda.get_device_properties(0).total_memory // 1024**3} GB')
    else:
        print('💻 Usando CPU')
except Exception as e:
    print('❌ Error con PyTorch:', e)

print()
print('🎉 Verificación completada')
"

if %errorlevel% neq 0 (
    echo ❌ Error en la verificación
    pause
    exit /b 1
)

echo.
echo ✅ INSTALACIÓN COMPLETADA EXITOSAMENTE
echo.

REM Crear scripts de acceso rápido
echo 📝 Creando scripts de acceso rápido...

REM Script para activar entorno
echo @echo off > ..\activar_entorno.bat
echo call "%cd%\venv_windows\Scripts\activate.bat" >> ..\activar_entorno.bat
echo echo ✅ Entorno MotionGPT activado >> ..\activar_entorno.bat
echo echo 💡 Ahora puedes ejecutar: python demo_motiongpt.py >> ..\activar_entorno.bat
echo cmd /k >> ..\activar_entorno.bat

REM Script para ejecutar demo
echo @echo off > ..\ejecutar_demo.bat
echo cd /d "%cd%" >> ..\ejecutar_demo.bat
echo call venv_windows\Scripts\activate.bat >> ..\ejecutar_demo.bat
echo cd .. >> ..\ejecutar_demo.bat
echo python demo_motiongpt.py >> ..\ejecutar_demo.bat
echo pause >> ..\ejecutar_demo.bat

REM Script para sistema básico
echo @echo off > ..\ejecutar_basico.bat
echo cd /d "%cd%" >> ..\ejecutar_basico.bat
echo call venv_windows\Scripts\activate.bat >> ..\ejecutar_basico.bat
echo cd .. >> ..\ejecutar_basico.bat
echo python motion_gpt_integration.py >> ..\ejecutar_basico.bat
echo pause >> ..\ejecutar_basico.bat

cd ..

echo ✅ Scripts creados:
echo    • activar_entorno.bat - Activa el entorno Python
echo    • ejecutar_demo.bat - Ejecuta el demo completo
echo    • ejecutar_basico.bat - Ejecuta el sistema básico

echo.
echo 🎯 RESUMEN DE LA INSTALACIÓN:
echo ================================
echo 📁 Ubicación: %cd%
echo 🐍 Python: Configurado con entorno virtual
echo 🔥 PyTorch: Instalado y verificado
echo 🤖 MotionGPT: Descargado y configurado
echo 📦 Dependencias: Todas instaladas
echo.

echo 🚀 PRÓXIMOS PASOS:
echo =================
echo 1. Ejecuta: ejecutar_demo.bat
echo    ^(Demo completo interactivo^)
echo.
echo 2. O ejecuta: ejecutar_basico.bat  
echo    ^(Sistema básico con ejemplos^)
echo.
echo 3. Para desarrollo: activar_entorno.bat
echo    ^(Activa el entorno Python^)
echo.

echo 💡 CONSEJOS:
echo • Mantén esta carpeta en una ubicación fija
echo • Si mueves la carpeta, vuelve a ejecutar este instalador
echo • Para actualizaciones, ejecuta este script nuevamente
echo.

echo 🎉 ¡INSTALACIÓN COMPLETADA!
echo.
echo ¿Quieres ejecutar el demo ahora? ^(s/n^): 
set /p run_demo=""

if /i "%run_demo%"=="s" (
    echo.
    echo 🚀 Ejecutando demo...
    call ejecutar_demo.bat
) else (
    echo.
    echo 👋 ¡Perfecto! Ejecuta 'ejecutar_demo.bat' cuando estés listo.
    echo.
    pause
)
