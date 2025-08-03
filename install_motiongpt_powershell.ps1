# Script de instalación para PowerShell
# Ejecutar como: PowerShell -ExecutionPolicy Bypass -File install_motiongpt_powershell.ps1

Write-Host "🚀 INSTALADOR MOTIONGPT PARA WINDOWS (PowerShell)" -ForegroundColor Green
Write-Host "=================================================" -ForegroundColor Green

# Verificar si Python está instalado
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✅ Python encontrado: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Python no está instalado" -ForegroundColor Red
    Write-Host "📥 Descarga desde: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "⚠️ Marca 'Add Python to PATH' durante la instalación" -ForegroundColor Yellow
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Verificar pip
try {
    $pipVersion = pip --version 2>&1
    Write-Host "✅ pip encontrado: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ pip no está disponible" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Verificar Git
try {
    $gitVersion = git --version 2>&1
    Write-Host "✅ Git encontrado: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ Git no está instalado" -ForegroundColor Red
    Write-Host "📥 Descarga desde: https://git-scm.com/download/win" -ForegroundColor Yellow
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host ""

# Crear directorio de trabajo
if (!(Test-Path "motiongpt_workspace")) {
    New-Item -ItemType Directory -Name "motiongpt_workspace"
}
Set-Location "motiongpt_workspace"

Write-Host "📦 Clonando MotionGPT..." -ForegroundColor Cyan

# Clonar repositorio
if (Test-Path "MotionGPT") {
    Write-Host "⚠️ MotionGPT ya existe. Actualizando..." -ForegroundColor Yellow
    Set-Location "MotionGPT"
    git pull origin main
    Set-Location ".."
} else {
    git clone https://github.com/OpenMotionLab/MotionGPT.git
    if ($LASTEXITCODE -ne 0) {
        Write-Host "❌ Error clonando MotionGPT" -ForegroundColor Red
        Read-Host "Presiona Enter para salir"
        exit 1
    }
}

Write-Host "✅ MotionGPT clonado correctamente" -ForegroundColor Green
Set-Location "MotionGPT"

Write-Host "🐍 Creando entorno virtual..." -ForegroundColor Cyan
python -m venv venv_motiongpt

if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ Error creando entorno virtual" -ForegroundColor Red
    Read-Host "Presiona Enter para salir"
    exit 1
}

# Activar entorno virtual
& "venv_motiongpt\Scripts\Activate.ps1"
Write-Host "✅ Entorno virtual activado" -ForegroundColor Green

# Actualizar pip
Write-Host "📦 Actualizando pip..." -ForegroundColor Cyan
python -m pip install --upgrade pip

# Instalar PyTorch
Write-Host "🔥 Instalando PyTorch..." -ForegroundColor Cyan
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Verificar CUDA
try {
    $cudaCheck = python -c "import torch; print('CUDA:', torch.cuda.is_available())" 2>$null
    Write-Host "🎮 $cudaCheck" -ForegroundColor Cyan
} catch {
    Write-Host "⚠️ No se pudo verificar CUDA" -ForegroundColor Yellow
}

# Instalar dependencias
Write-Host "📋 Instalando dependencias..." -ForegroundColor Cyan

$dependencies = @(
    "numpy", "scipy", "matplotlib",
    "transformers", "diffusers", "accelerate", 
    "omegaconf", "hydra-core",
    "einops", "rich", "tqdm",
    "opencv-python", "Pillow",
    "trimesh", "smplx",
    "requests", "urllib3",
    "scikit-learn", "pandas"
)

foreach ($dep in $dependencies) {
    Write-Host "  Instalando $dep..." -ForegroundColor Gray
    pip install $dep --quiet
}

# Verificar instalación
Write-Host "🔍 Verificando instalación..." -ForegroundColor Cyan

$verificationScript = @"
import sys
print('🐍 Python:', sys.version.split()[0])

try:
    import torch
    print('✅ PyTorch:', torch.__version__)
    print('🎮 CUDA disponible:', torch.cuda.is_available())
    if torch.cuda.is_available():
        print('🚀 GPU:', torch.cuda.get_device_name(0))
except ImportError:
    print('❌ PyTorch no disponible')

modules = ['numpy', 'matplotlib', 'transformers', 'omegaconf']
for module in modules:
    try:
        __import__(module)
        print(f'✅ {module} disponible')
    except ImportError:
        print(f'❌ {module} no disponible')

print('🎉 Verificación completada')
"@

python -c $verificationScript

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✅ MotionGPT instalado correctamente" -ForegroundColor Green
    Write-Host ""
    Write-Host "🎯 PRÓXIMOS PASOS:" -ForegroundColor Yellow
    Write-Host "1. Ejecuta: .\run_demo_windows.bat" -ForegroundColor White
    Write-Host "2. O usa: .\run_basic_windows.bat" -ForegroundColor White
    Write-Host ""
    Write-Host "📁 Ubicación: $PWD" -ForegroundColor Cyan
} else {
    Write-Host "❌ Error en la verificación" -ForegroundColor Red
}

Write-Host ""
Write-Host "🎉 ¡Instalación completada!" -ForegroundColor Green
Read-Host "Presiona Enter para continuar"
