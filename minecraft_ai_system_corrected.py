#!/usr/bin/env python3
"""
MINECRAFT AI SYSTEM - Versión corregida con trazado manual
Sistema alternativo de inicio directo
"""

import tkinter as tk
from tkinter import messagebox
import sys
import os

# Agregar scripts al path
sys.path.append(os.path.join(os.path.dirname(__file__), 'scripts'))

def quick_start():
    """Inicio rápido del sistema"""
    print("🚀 INICIO RÁPIDO - Minecraft AI Animator")
    
    try:
        from scripts.skeleton_visualizer import SkeletonVisualizer
        
        # Crear ventana principal directamente
        root = tk.Tk()
        
        # Configuración inicial
        root.title("🎮 Minecraft AI - Inicio Rápido")
        root.geometry("1600x1000")
        root.configure(bg='darkgray')
        
        # Crear aplicación
        app = SkeletonVisualizer(root)
        
        print("✅ Sistema iniciado en modo rápido")
        print("🖊️  Usa 'REALIZAR TRAZOS' para conexiones manuales")
        
        # Iniciar
        root.mainloop()
        
    except ImportError as e:
        print(f"❌ Error de importación: {e}")
        messagebox.showerror("Error", f"No se pudo importar el visualizador: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")
        messagebox.showerror("Error", f"Error al iniciar: {e}")

def main():
    """Función principal alternativa"""
    print("🎮 MINECRAFT AI SYSTEM - VERSIÓN CORREGIDA")
    print("=" * 50)
    
    # Verificar si existe el directorio scripts
    if not os.path.exists('scripts'):
        print("❌ Directorio 'scripts' no encontrado")
        print("Creando estructura de directorios...")
        os.makedirs('scripts', exist_ok=True)
        os.makedirs('estructura', exist_ok=True)
        os.makedirs('frames_output', exist_ok=True)
    
    # Inicio rápido
    quick_start()

if __name__ == "__main__":
    main()
