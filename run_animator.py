#!/usr/bin/env python3
"""
Script de inicio rápido para Minecraft AI Animator
"""

import os
import sys

def main():
    """Función principal de inicio"""
    print("🎮 MINECRAFT AI ANIMATOR - INICIO RÁPIDO")
    print("=" * 50)
    
    # Verificar si existe el archivo standalone
    standalone_file = "minecraft_animator_standalone.py"
    main_file = "main_minecraft_ai.py"
    
    if os.path.exists(standalone_file):
        print("✅ Encontrado archivo standalone")
        print("🚀 Iniciando versión standalone...")
        print("✅ MOVIMIENTO JERÁRQUICO INCLUIDO")
        print("=" * 50)
        
        # Ejecutar standalone
        try:
            exec(open(standalone_file).read())
        except Exception as e:
            print(f"❌ Error ejecutando standalone: {e}")
            
    elif os.path.exists(main_file):
        print("✅ Encontrado archivo principal")
        print("🚀 Iniciando versión modular...")
        print("✅ MOVIMIENTO JERÁRQUICO INCLUIDO")
        print("=" * 50)
        
        # Ejecutar main
        try:
            exec(open(main_file).read())
        except Exception as e:
            print(f"❌ Error ejecutando main: {e}")
            
    else:
        print("❌ No se encontraron archivos de inicio")
        print("Archivos necesarios:")
        print(f"  • {standalone_file}")
        print(f"  • {main_file}")
        sys.exit(1)

if __name__ == "__main__":
    main()
