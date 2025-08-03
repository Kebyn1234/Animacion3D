#!/bin/bash

# Script de instalación automática para MotionGPT
# Uso: bash install_motiongpt.sh

echo "🚀 INSTALADOR AUTOMÁTICO DE MOTIONGPT"
echo "====================================="

# Verificar si Git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Git no está instalado. Por favor instala Git primero."
    exit 1
fi

# Verificar si Python está instalado
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no está instalado. Por favor instala Python 3 primero."
    exit 1
fi

# Verificar si pip está instalado
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 no está instalado. Por favor instala pip3 primero."
    exit 1
fi

echo "✅ Dependencias básicas verificadas"

# Crear directorio de trabajo si no existe
mkdir -p motiongpt_workspace
cd motiongpt_workspace

echo "📦 Clonando MotionGPT desde GitHub..."

# Clonar el repositorio
if [ -d "MotionGPT" ]; then
    echo "⚠️ MotionGPT ya existe. Actualizando..."
    cd MotionGPT
    git pull origin main
    cd ..
else
    git clone https://github.com/OpenMotionLab/MotionGPT.git
    if [ $? -ne 0 ]; then
        echo "❌ Error clonando MotionGPT"
        exit 1
    fi
fi

echo "✅ MotionGPT clonado correctamente"

# Entrar al directorio
cd MotionGPT

echo "📦 Instalando dependencias de Python..."

# Crear entorno virtual (opcional pero recomendado)
if command -v python3 -m venv &> /dev/null; then
    echo "🐍 Creando entorno virtual..."
    python3 -m venv venv_motiongpt
    source venv_motiongpt/bin/activate
    echo "✅ Entorno virtual activado"
fi

# Actualizar pip
pip3 install --upgrade pip

# Instalar PyTorch (versión compatible)
echo "🔥 Instalando PyTorch..."
pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Instalar dependencias desde requirements.txt si existe
if [ -f "requirements.txt" ]; then
    echo "📋 Instalando desde requirements.txt..."
    pip3 install -r requirements.txt
else
    echo "📋 Instalando dependencias manualmente..."
    # Dependencias principales de MotionGPT
    pip3 install numpy scipy matplotlib
    pip3 install transformers diffusers accelerate
    pip3 install omegaconf hydra-core
    pip3 install einops rich tqdm
    pip3 install opencv-python Pillow
    pip3 install trimesh smplx
fi

# Instalar dependencias adicionales para nuestro sistema
echo "🔧 Instalando dependencias adicionales..."
pip3 install tkinter matplotlib scipy numpy

# Verificar instalación
echo "🔍 Verificando instalación..."

python3 -c "
import torch
import numpy as np
import matplotlib.pyplot as plt
print('✅ PyTorch:', torch.__version__)
print('✅ NumPy:', np.__version__)
print('✅ Matplotlib disponible')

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

if [ $? -eq 0 ]; then
    echo "✅ MotionGPT instalado correctamente"
    echo ""
    echo "🎯 PRÓXIMOS PASOS:"
    echo "1. Activa el entorno virtual: source MotionGPT/venv_motiongpt/bin/activate"
    echo "2. Ejecuta el demo: python3 demo_motiongpt.py"
    echo "3. O usa el sistema integrado: python3 motion_gpt_integration.py"
    echo ""
    echo "📁 Ubicación: $(pwd)"
else
    echo "❌ Error en la verificación de la instalación"
    exit 1
fi

echo "🎉 ¡Instalación completada exitosamente!"
