#!/usr/bin/env python3
"""
Demo completo de integración MotionGPT con Minecraft Animator
Muestra todas las funcionalidades del sistema
"""

import os
import sys
import time
import json
from pathlib import Path
from typing import List, Dict, Any

# Agregar el directorio actual al path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from motion_gpt_integration import EnhancedMinecraftAnimator, MotionGPTConfig, auto_install_motiongpt

class MotionGPTDemo:
    """Demo interactivo del sistema MotionGPT + Minecraft"""
    
    def __init__(self):
        self.animator = None
        self.demo_results = []
        
    def run_demo(self):
        """Ejecuta el demo completo"""
        print("🎮 DEMO: MOTIONGPT + MINECRAFT ANIMATOR")
        print("=" * 60)
        print("Este demo muestra la integración completa de MotionGPT")
        print("con nuestro sistema de animación de Minecraft.")
        print("=" * 60)
        
        # Paso 1: Verificar instalación
        if not self.check_installation():
            return
        
        # Paso 2: Inicializar sistema
        if not self.initialize_system():
            return
        
        # Paso 3: Demos básicos
        self.run_basic_demos()
        
        # Paso 4: Demos avanzados
        self.run_advanced_demos()
        
        # Paso 5: Demo interactivo
        self.run_interactive_demo()
        
        # Paso 6: Mostrar resultados
        self.show_results()
        
        print("\n🎉 Demo completado exitosamente!")
        print("Revisa las carpetas 'animations_motiongpt' y 'demo_results'")
    
    def check_installation(self) -> bool:
        """Verifica e instala MotionGPT si es necesario"""
        print("\n📦 PASO 1: Verificando instalación de MotionGPT...")
        
        if not Path("MotionGPT").exists():
            print("⚠️ MotionGPT no encontrado. ¿Deseas instalarlo? (s/n): ", end="")
            response = input().lower().strip()
            
            if response in ['s', 'si', 'y', 'yes']:
                print("📥 Instalando MotionGPT...")
                if auto_install_motiongpt():
                    print("✅ MotionGPT instalado correctamente")
                    return True
                else:
                    print("❌ Error en la instalación")
                    print("💡 El demo continuará con el sistema de respaldo")
                    return True
            else:
                print("💡 Continuando con sistema de respaldo")
                return True
        else:
            print("✅ MotionGPT encontrado")
            return True
    
    def initialize_system(self) -> bool:
        """Inicializa el sistema de animación"""
        print("\n🚀 PASO 2: Inicializando sistema...")
        
        # Configuración optimizada
        config = MotionGPTConfig(
            device="cuda" if self.has_cuda() else "cpu",
            fps=20,
            max_length=100,
            use_fallback=True
        )
        
        self.animator = EnhancedMinecraftAnimator(config)
        
        if self.animator.initialize():
            stats = self.animator.get_animation_stats()
            print(f"✅ Sistema inicializado")
            print(f"   Dispositivo: {stats['device']}")
            print(f"   MotionGPT: {'✅' if stats['motiongpt_available'] else '❌ (usando respaldo)'}")
            return True
        else:
            print("❌ Error inicializando sistema")
            return False
    
    def has_cuda(self) -> bool:
        """Verifica si CUDA está disponible"""
        try:
            import torch
            return torch.cuda.is_available()
        except ImportError:
            return False
    
    def run_basic_demos(self):
        """Ejecuta demos básicos"""
        print("\n🎯 PASO 3: Demos básicos")
        print("-" * 40)
        
        basic_prompts = [
            ("Caminar básico", "Steve camina normalmente"),
            ("Correr rápido", "Alex corre muy rápidamente"),
            ("Salto alegre", "Steve salta de alegría"),
            ("Baile celebración", "Alex baila celebrando"),
            ("Idle nervioso", "Steve está parado nerviosamente")
        ]
        
        for name, prompt in basic_prompts:
            print(f"\n🎬 {name}: '{prompt}'")
            result = self.animator.generate_animation_from_text(prompt)
            
            if result["success"]:
                # Guardar resultado
                filename = f"basic_{name.lower().replace(' ', '_')}.json"
                self.animator.save_animation(result["animation"], filename, "demo_results/basic")
                
                metadata = result["metadata"]
                print(f"   ✅ {metadata['total_frames']} frames, {metadata['duration']:.1f}s")
                print(f"   📁 Guardado como: {filename}")
                
                self.demo_results.append({
                    "category": "basic",
                    "name": name,
                    "prompt": prompt,
                    "success": True,
                    "metadata": metadata
                })
            else:
                print(f"   ❌ Error: {result.get('error', 'Desconocido')}")
                self.demo_results.append({
                    "category": "basic",
                    "name": name,
                    "prompt": prompt,
                    "success": False,
                    "error": result.get('error')
                })
            
            time.sleep(0.5)  # Pausa entre generaciones
    
    def run_advanced_demos(self):
        """Ejecuta demos avanzados"""
        print("\n🔬 PASO 4: Demos avanzados")
        print("-" * 40)
        
        # Demo 1: Diferentes personajes
        print("\n👥 Demo 4.1: Diferentes personajes")
        characters = ["steve", "alex", "zombie", "skeleton"]
        base_action = "camina lentamente"
        
        for character in characters:
            prompt = f"{character} {base_action}"
            print(f"   🎭 {character}: {prompt}")
            
            result = self.animator.generate_animation_from_text(prompt, character)
            
            if result["success"]:
                filename = f"advanced_character_{character}.json"
                self.animator.save_animation(result["animation"], filename, "demo_results/advanced")
                print(f"      ✅ Generado para {character}")
            else:
                print(f"      ❌ Error con {character}")
            
            time.sleep(0.3)
        
        # Demo 2: Emociones y modificadores
        print("\n😊 Demo 4.2: Emociones y modificadores")
        emotion_prompts = [
            ("Nervioso", "Steve camina nerviosamente mirando alrededor"),
            ("Alegre", "Alex camina alegremente silbando"),
            ("Cansado", "Steve camina muy lentamente, cansado"),
            ("Enojado", "Alex camina agresivamente con pasos fuertes")
        ]
        
        for emotion, prompt in emotion_prompts:
            print(f"   😄 {emotion}: {prompt}")
            result = self.animator.generate_animation_from_text(prompt)
            
            if result["success"]:
                filename = f"advanced_emotion_{emotion.lower()}.json"
                self.animator.save_animation(result["animation"], filename, "demo_results/advanced")
                print(f"      ✅ {result['metadata']['total_frames']} frames")
            
            time.sleep(0.3)
        
        # Demo 3: Acciones específicas de Minecraft
        print("\n⛏️ Demo 4.3: Acciones específicas de Minecraft")
        minecraft_actions = [
            ("Minería", "Steve mina con su pico concentradamente"),
            ("Construcción", "Alex coloca bloques cuidadosamente"),
            ("Combate", "Steve lucha con una espada contra enemigos"),
            ("Exploración", "Alex explora una cueva con antorcha")
        ]
        
        for action, prompt in minecraft_actions:
            print(f"   ⚒️ {action}: {prompt}")
            result = self.animator.generate_animation_from_text(prompt)
            
            if result["success"]:
                filename = f"advanced_action_{action.lower()}.json"
                self.animator.save_animation(result["animation"], filename, "demo_results/advanced")
                print(f"      ✅ Duración: {result['metadata']['duration']:.1f}s")
            
            time.sleep(0.3)
        
        # Demo 4: Mejoras de animaciones
        print("\n🔧 Demo 4.4: Mejoras de animaciones existentes")
        
        # Generar animación base
        base_result = self.animator.generate_animation_from_text("Steve camina normalmente")
        
        if base_result["success"]:
            enhancements = [
                ("Más suave", "hacer el movimiento más suave y fluido"),
                ("Más dramático", "hacer el movimiento más dramático y exagerado"),
                ("Más lento", "hacer el movimiento más lento y pausado"),
                ("Más energético", "hacer el movimiento más energético y vigoroso")
            ]
            
            for enhancement_name, enhancement_prompt in enhancements:
                print(f"   🔧 {enhancement_name}: {enhancement_prompt}")
                
                enhanced_result = self.animator.enhance_animation(
                    base_result["animation"], 
                    enhancement_prompt
                )
                
                if enhanced_result["success"]:
                    filename = f"advanced_enhanced_{enhancement_name.lower().replace(' ', '_')}.json"
                    self.animator.save_animation(enhanced_result["animation"], filename, "demo_results/advanced")
                    print(f"      ✅ Mejorado: {enhanced_result['metadata']['enhanced_frames']} frames")
                
                time.sleep(0.2)
    
    def run_interactive_demo(self):
        """Ejecuta demo interactivo"""
        print("\n🎮 PASO 5: Demo interactivo")
        print("-" * 40)
        print("Ahora puedes probar el sistema con tus propios prompts!")
        print("Escribe 'salir' para terminar el demo interactivo.")
        print()
        
        interactive_count = 0
        
        while True:
            try:
                prompt = input("🎬 Ingresa tu prompt de animación: ").strip()
                
                if prompt.lower() in ['salir', 'exit', 'quit', '']:
                    break
                
                if len(prompt) < 3:
                    print("⚠️ Prompt muy corto. Intenta algo más descriptivo.")
                    continue
                
                print(f"🚀 Generando: '{prompt}'...")
                
                # Permitir especificar personaje
                if any(char in prompt.lower() for char in ['alex', 'zombie', 'skeleton', 'creeper']):
                    # Extraer personaje del prompt
                    character = "steve"  # default
                    for char in ['alex', 'zombie', 'skeleton', 'creeper']:
                        if char in prompt.lower():
                            character = char
                            break
                else:
                    character = "steve"
                
                result = self.animator.generate_animation_from_text(prompt, character)
                
                if result["success"]:
                    interactive_count += 1
                    filename = f"interactive_{interactive_count:02d}.json"
                    self.animator.save_animation(result["animation"], filename, "demo_results/interactive")
                    
                    metadata = result["metadata"]
                    print(f"✅ ¡Animación generada exitosamente!")
                    print(f"   📊 {metadata['total_frames']} frames, {metadata['duration']:.1f}s")
                    print(f"   🎭 Personaje: {character}")
                    print(f"   🤖 Generado por: {metadata['generated_by']}")
                    print(f"   💾 Guardado como: {filename}")
                    
                    # Preguntar si quiere mejorar la animación
                    enhance = input("🔧 ¿Quieres mejorar esta animación? (s/n): ").lower().strip()
                    if enhance in ['s', 'si', 'y', 'yes']:
                        enhancement_prompt = input("🎨 ¿Cómo quieres mejorarla?: ").strip()
                        if enhancement_prompt:
                            enhanced_result = self.animator.enhance_animation(result["animation"], enhancement_prompt)
                            if enhanced_result["success"]:
                                enhanced_filename = f"interactive_{interactive_count:02d}_enhanced.json"
                                self.animator.save_animation(enhanced_result["animation"], enhanced_filename, "demo_results/interactive")
                                print(f"✨ ¡Animación mejorada! Guardada como: {enhanced_filename}")
                            else:
                                print("❌ Error mejorando la animación")
                
                else:
                    print(f"❌ Error generando animación: {result.get('error', 'Desconocido')}")
                
                print()  # Línea en blanco para separar
                
            except KeyboardInterrupt:
                print("\n👋 Demo interactivo interrumpido por el usuario")
                break
            except Exception as e:
                print(f"❌ Error inesperado: {e}")
                continue
        
        print(f"📊 Demo interactivo completado. Generaste {interactive_count} animaciones personalizadas.")
    
    def show_results(self):
        """Muestra resumen de resultados"""
        print("\n📊 PASO 6: Resumen de resultados")
        print("-" * 40)
        
        # Estadísticas del sistema
        stats = self.animator.get_animation_stats()
        print(f"🎮 Estadísticas del sistema:")
        print(f"   Animaciones generadas: {stats['animations_generated']}")
        print(f"   MotionGPT disponible: {'✅' if stats['motiongpt_available'] else '❌'}")
        print(f"   Dispositivo usado: {stats['device']}")
        
        # Resumen por categorías
        categories = {}
        successful = 0
        total = 0
        
        for result in self.demo_results:
            category = result["category"]
            if category not in categories:
                categories[category] = {"total": 0, "successful": 0}
            
            categories[category]["total"] += 1
            total += 1
            
            if result["success"]:
                categories[category]["successful"] += 1
                successful += 1
        
        print(f"\n📈 Resumen por categorías:")
        for category, data in categories.items():
            success_rate = (data["successful"] / data["total"]) * 100
            print(f"   {category.title()}: {data['successful']}/{data['total']} ({success_rate:.1f}%)")
        
        print(f"\n🎯 Tasa de éxito general: {successful}/{total} ({(successful/total)*100:.1f}%)")
        
        # Archivos generados
        demo_dirs = ["demo_results/basic", "demo_results/advanced", "demo_results/interactive"]
        total_files = 0
        
        print(f"\n📁 Archivos generados:")
        for directory in demo_dirs:
            if os.path.exists(directory):
                files = [f for f in os.listdir(directory) if f.endswith('.json')]
                total_files += len(files)
                print(f"   {directory}: {len(files)} archivos")
        
        print(f"   Total: {total_files} archivos de animación")
        
        # Recomendaciones
        print(f"\n💡 Recomendaciones:")
        if not stats['motiongpt_available']:
            print("   • Instala MotionGPT completo para mejores resultados")
            print("   • Considera usar GPU para mayor velocidad")
        
        print("   • Experimenta con prompts más descriptivos")
        print("   • Usa modificadores emocionales (nervioso, alegre, etc.)")
        print("   • Prueba diferentes personajes (steve, alex, zombie, etc.)")
        print("   • Combina acciones con contexto (minar en cueva oscura)")
        
        # Próximos pasos
        print(f"\n🚀 Próximos pasos:")
        print("   • Integra las animaciones con tu visualizador 3D")
        print("   • Experimenta con el sistema de mejoras")
        print("   • Crea tus propias secuencias de animación")
        print("   • Exporta a formatos de Mine-imator o Blender")

def main():
    """Función principal del demo"""
    try:
        demo = MotionGPTDemo()
        demo.run_demo()
        
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrumpido por el usuario")
        print("¡Gracias por probar MotionGPT + Minecraft Animator!")
        
    except Exception as e:
        print(f"\n❌ Error crítico en el demo: {e}")
        print("Por favor reporta este error para mejoras futuras")

if __name__ == "__main__":
    main()
