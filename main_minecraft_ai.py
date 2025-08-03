#!/usr/bin/env python3
"""
MINECRAFT AI ANIMATOR - Punto de entrada principal
Sistema de animación con IA y trazado manual para Minecraft Steve
"""

import sys
import os
import tkinter as tk
from tkinter import messagebox
import json

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(__file__))

try:
    from skeleton_visualizer import SkeletonVisualizer
    from data_structures import SkeletonStructure
    from minecraft_structures import MinecraftStructures
except ImportError as e:
    print(f"Error al importar módulos: {e}")
    print("Asegúrate de que todos los archivos estén en el mismo directorio")
    sys.exit(1)

class MinecraftAISystem:
    """Sistema principal de Minecraft AI Animator"""
    
    def __init__(self):
        self.version = "2.0.0"
        self.title = "🎮 MINECRAFT AI ANIMATOR - CON MOVIMIENTO JERÁRQUICO"
        
        # Crear directorios necesarios
        self.create_directories()
        
        # Verificar dependencias
        self.check_dependencies()
        
    def create_directories(self):
        """Crea los directorios necesarios"""
        directories = [
            "estructura",
            "frames_output", 
            "animations",
            "manual_traces",
            "ai_models",
            "exports"
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ Directorio '{directory}' verificado")
    
    def check_dependencies(self):
        """Verifica las dependencias necesarias"""
        required_modules = [
            'tkinter',
            'matplotlib',
            'numpy',
            'json'
        ]
        
        missing_modules = []
        
        for module in required_modules:
            try:
                __import__(module)
                print(f"✅ {module} disponible")
            except ImportError:
                missing_modules.append(module)
                print(f"❌ {module} NO disponible")
        
        if missing_modules:
            print(f"\n⚠️  MÓDULOS FALTANTES: {', '.join(missing_modules)}")
            print("Instala con: pip install matplotlib numpy")
            return False
        
        print("✅ Todas las dependencias están disponibles")
        return True
    
    def show_startup_info(self):
        """Muestra información de inicio"""
        startup_info = f"""
╔══════════════════════════════════════════════════════════════╗
║                    🎮 MINECRAFT AI ANIMATOR                   ║
║                     Versión {self.version} - Con Movimiento Jerárquico    ║
╠══════════════════════════════════════════════════════════════╣
║                                                              ║
║  🤖 CARACTERÍSTICAS PRINCIPALES:                             ║
║  • Animación de esqueletos con IA                           ║
║  • Trazado manual de conexiones                             ║
║  • 4 vistas simultáneas (3D, Frontal, Superior, Lateral)    ║
║  • Movimiento jerárquico dinámico                           ║
║  • Exportación para Mine-imator                             ║
║  • Sistema de aprendizaje automático                        ║
║                                                              ║
║  🖊️  TRAZADO MANUAL:                                         ║
║  1. Haz clic en "REALIZAR TRAZOS"                           ║
║  2. Selecciona dos puntos en cualquier vista                ║
║  3. Se conectarán automáticamente                           ║
║  4. Conexiones manuales aparecen en CIAN                    ║
║  5. Las líneas siguen el movimiento de los puntos           ║
║                                                              ║
║  🎯 COMANDOS DE IA DISPONIBLES:                              ║
║  • caminar - Animación de caminar                           ║
║  • correr - Animación de correr                             ║
║  • saltar - Animación de saltar                             ║
║  • bailar - Animación de baile                              ║
║                                                              ║
║  ✅ MOVIMIENTO JERÁRQUICO:                                   ║
║  • Las líneas siguen el movimiento de los puntos            ║
║  • Transformaciones aplicadas correctamente                 ║
║  • Esqueleto se mueve como una unidad coherente             ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
        """
        print(startup_info)
    
    def create_default_structure(self):
        """Crea la estructura por defecto de Steve"""
        structure_file = os.path.join("estructura", "steve_default.json")
        
        if not os.path.exists(structure_file):
            print("📁 Creando estructura por defecto de Steve...")
            
            # Estructura básica de Steve
            steve_structure = {
                "name": "Steve",
                "version": "2.0",
                "parts": [
                    {
                        "name": "body",
                        "position": [0, 12, 0],
                        "type": "pivot",
                        "parts": [
                            {
                                "name": "head",
                                "position": [0, 24, 0],
                                "type": "pivot"
                            },
                            {
                                "name": "right_arm", 
                                "position": [-6, 22, 0],
                                "type": "pivot",
                                "parts": [
                                    {
                                        "name": "bend_right_arm",
                                        "position": [-6, 16, 0],
                                        "type": "bend"
                                    }
                                ]
                            },
                            {
                                "name": "left_arm",
                                "position": [6, 22, 0], 
                                "type": "pivot",
                                "parts": [
                                    {
                                        "name": "bend_left_arm",
                                        "position": [6, 16, 0],
                                        "type": "bend"
                                    }
                                ]
                            },
                            {
                                "name": "right_leg",
                                "position": [-2, 12, 0],
                                "type": "pivot",
                                "parts": [
                                    {
                                        "name": "bend_right_leg",
                                        "position": [-2, 6, 0],
                                        "type": "bend"
                                    }
                                ]
                            },
                            {
                                "name": "left_leg",
                                "position": [2, 12, 0],
                                "type": "pivot", 
                                "parts": [
                                    {
                                        "name": "bend_left_leg",
                                        "position": [2, 6, 0],
                                        "type": "bend"
                                    }
                                ]
                            }
                        ]
                    }
                ]
            }
            
            with open(structure_file, 'w', encoding='utf-8') as f:
                json.dump(steve_structure, f, indent=4, ensure_ascii=False)
            
            print(f"✅ Estructura por defecto creada: {structure_file}")
        else:
            print("✅ Estructura por defecto ya existe")
    
    def run(self):
        """Ejecuta el sistema principal"""
        print("🚀 Iniciando Minecraft AI Animator...")
        
        # Mostrar información de inicio
        self.show_startup_info()
        
        # Crear estructura por defecto
        self.create_default_structure()
        
        # Crear ventana principal
        print("🖥️  Iniciando interfaz gráfica...")
        
        try:
            root = tk.Tk()
            root.withdraw()  # Ocultar ventana principal temporalmente
            
            # Mostrar splash screen
            self.show_splash_screen(root)
            
            # Crear aplicación principal
            app = SkeletonVisualizer(root)
            
            # Mostrar ventana principal
            root.deiconify()
            
            print("✅ Sistema iniciado correctamente")
            print("🎮 ¡Disfruta animando con Minecraft AI!")
            print("✅ MOVIMIENTO JERÁRQUICO ACTIVADO - Las líneas siguen a los puntos")
            
            # Iniciar loop principal
            root.mainloop()
            
        except Exception as e:
            print(f"❌ Error al iniciar la interfaz: {e}")
            messagebox.showerror("Error", f"Error al iniciar el sistema: {e}")
            sys.exit(1)
    
    def show_splash_screen(self, parent):
        """Muestra pantalla de carga"""
        splash = tk.Toplevel(parent)
        splash.title("Minecraft AI Animator")
        splash.geometry("500x350")
        splash.configure(bg='black')
        splash.resizable(False, False)
        
        # Centrar ventana
        splash.transient(parent)
        splash.grab_set()
        
        # Contenido del splash
        title_label = tk.Label(splash, text="🎮 MINECRAFT AI ANIMATOR", 
                              font=('Arial', 18, 'bold'), 
                              fg='lime', bg='black')
        title_label.pack(pady=20)
        
        version_label = tk.Label(splash, text=f"Versión {self.version}", 
                                font=('Arial', 12), 
                                fg='white', bg='black')
        version_label.pack(pady=5)
        
        subtitle_label = tk.Label(splash, text="Con Movimiento Jerárquico Dinámico", 
                                 font=('Arial', 10), 
                                 fg='cyan', bg='black')
        subtitle_label.pack(pady=5)
        
        feature_label = tk.Label(splash, text="✅ Las líneas siguen el movimiento de los puntos", 
                                font=('Arial', 10), 
                                fg='lightgreen', bg='black')
        feature_label.pack(pady=5)
        
        loading_label = tk.Label(splash, text="Cargando sistema...", 
                                font=('Arial', 10), 
                                fg='yellow', bg='black')
        loading_label.pack(pady=20)
        
        # Barra de progreso simulada
        progress_frame = tk.Frame(splash, bg='black')
        progress_frame.pack(pady=10)
        
        progress_bar = tk.Frame(progress_frame, bg='lime', height=10, width=0)
        progress_bar.pack()
        
        # Simular carga
        for i in range(101):
            progress_bar.config(width=i*3)
            if i < 30:
                loading_label.config(text=f"Inicializando módulos... {i}%")
            elif i < 60:
                loading_label.config(text=f"Configurando movimiento jerárquico... {i}%")
            elif i < 90:
                loading_label.config(text=f"Preparando interfaz... {i}%")
            else:
                loading_label.config(text=f"Finalizando... {i}%")
            splash.update()
            splash.after(20)
        
        loading_label.config(text="¡Sistema listo con movimiento jerárquico!")
        splash.after(1000)
        splash.destroy()

def main():
    """Función principal de entrada"""
    print("=" * 70)
    print("🎮 MINECRAFT AI ANIMATOR - INICIANDO SISTEMA MODULAR")
    print("=" * 70)
    
    try:
        # Crear y ejecutar sistema
        system = MinecraftAISystem()
        system.run()
        
    except KeyboardInterrupt:
        print("\n⚠️  Sistema interrumpido por el usuario")
        sys.exit(0)
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
