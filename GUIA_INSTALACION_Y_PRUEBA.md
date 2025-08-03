# 🚀 Guía de Instalación y Prueba - Sistema IA para Mine-imator

## 📁 Paso 1: Guardar y Organizar los Archivos

### 1.1 Crear la Estructura de Carpetas
```bash
# En tu carpeta actual, crear:
mkdir minecraft_ai_v3
cd minecraft_ai_v3

# Crear subcarpetas
mkdir core rl_agent ai_generator evaluation ui data_collection legacy models data utils tests scripts config
```

### 1.2 Guardar los Documentos de Planificación
Guarda estos archivos en la carpeta `docs/`:
```bash
mkdir docs
# Mover los archivos .md a docs/
```

- `plan_sistema_ia_real.md`
- `arquitectura_rl_system.md` 
- `interfaz_entrenamiento_ia.md`
- `plan_ia_especializado_mineimator.md`
- `plan_implementacion_cronograma.md`
- `estructura_sistema_nuevo.md`
- `guia_migracion_completa.md`

## 🔧 Paso 2: Instalación Rápida para Pruebas

### 2.1 Verificar Python
```bash
python --version
# Debe ser Python 3.8 o superior
```

### 2.2 Instalar Dependencias Básicas
```bash
pip install torch torchvision numpy matplotlib tkinter-dev
```

## 🧪 Paso 3: Crear Prototipo de Prueba

### 3.1 Crear archivo de prueba básico
Crea `test_prototype.py`:

```python
#!/usr/bin/env python3
"""
PROTOTIPO DE PRUEBA - Sistema IA para Mine-imator
Versión simplificada para probar conceptos básicos
"""

import tkinter as tk
from tkinter import messagebox, filedialog
import json
import math
import random
import os
from typing import Dict, List

class CharacterAnalyzer:
    """Analizador básico de estructuras de personajes"""
    
    def analyze_structure(self, structure_file: str) -> Dict:
        """Analiza estructura de personaje"""
        try:
            with open(structure_file, 'r', encoding='utf-8') as f:
                structure = json.load(f)
            
            # Análisis básico
            parts = structure.get('parts', [])
            part_names = [part.get('name', '').lower() for part in parts if isinstance(part, dict)]
            
            # Detectar tipo de anatomía
            anatomy_type = self.detect_anatomy_type(part_names)
            
            return {
                'character_name': structure.get('name', 'Unknown'),
                'anatomy_type': anatomy_type,
                'total_parts': len(parts),
                'part_names': part_names,
                'analysis_success': True
            }
            
        except Exception as e:
            return {
                'character_name': 'Error',
                'anatomy_type': 'unknown',
                'total_parts': 0,
                'part_names': [],
                'analysis_success': False,
                'error': str(e)
            }
    
    def detect_anatomy_type(self, part_names: List[str]) -> str:
        """Detecta tipo de anatomía básico"""
        part_text = ' '.join(part_names)
        
        if 'leg' in part_text:
            leg_count = sum(1 for name in part_names if 'leg' in name)
            if leg_count == 2:
                return 'humanoid'
            elif leg_count >= 4:
                return 'quadruped'
        
        if 'wing' in part_text:
            return 'bird'
        
        if 'creeper' in part_text or 'tentacle' in part_text:
            return 'unique'
        
        return 'humanoid'  # Por defecto

class SimpleAnimationGenerator:
    """Generador de animaciones simplificado con IA básica"""
    
    def __init__(self):
        self.animation_patterns = {
            'humanoid': {
                'caminar': {'leg_range': 45, 'arm_range': 25, 'speed': 1.0},
                'correr': {'leg_range': 70, 'arm_range': 40, 'speed': 1.5},
                'saltar': {'leg_range': 90, 'arm_range': 60, 'speed': 0.8}
            },
            'quadruped': {
                'caminar': {'leg_range': 30, 'body_sway': 5, 'speed': 0.8},
                'correr': {'leg_range': 60, 'body_sway': 10, 'speed': 1.2},
                'galope': {'leg_range': 80, 'body_sway': 15, 'speed': 2.0}
            },
            'bird': {
                'caminar': {'leg_range': 20, 'wing_flutter': 10, 'speed': 1.2},
                'volar': {'wing_range': 60, 'body_tilt': 15, 'speed': 1.8},
                'picotear': {'head_range': 45, 'body_tilt': 20, 'speed': 2.5}
            },
            'unique': {
                'caminar': {'stiffness': 0.8, 'mechanical': True, 'speed': 0.6},
                'explotar': {'expansion': 1.5, 'shake': 10, 'speed': 3.0}
            }
        }
        
        # "IA" básica - variaciones aleatorias inteligentes
        self.learning_factor = 1.0
        self.user_preferences = {'fluidity': 0.5, 'creativity': 0.5}
    
    def generate_animation(self, character_analysis: Dict, command: str, frames: int = 30) -> Dict:
        """Genera animación adaptada al personaje"""
        anatomy_type = character_analysis['anatomy_type']
        character_name = character_analysis['character_name']
        
        # Obtener patrón base
        patterns = self.animation_patterns.get(anatomy_type, self.animation_patterns['humanoid'])
        base_pattern = patterns.get(command.lower(), list(patterns.values())[0])
        
        # Aplicar "IA" - variaciones inteligentes
        smart_variations = self.apply_smart_variations(base_pattern, character_name, command)
        
        # Generar frames
        animation_frames = self.generate_frames(smart_variations, frames, anatomy_type)
        
        return {
            'character_name': character_name,
            'anatomy_type': anatomy_type,
            'command': command,
            'frames': animation_frames,
            'total_frames': len(animation_frames),
            'generated_by': 'IA_Prototype_v1.0',
            'variations_applied': smart_variations,
            'export_ready': True
        }
    
    def apply_smart_variations(self, base_pattern: Dict, character_name: str, command: str) -> Dict:
        """Aplica variaciones inteligentes según el personaje"""
        variations = base_pattern.copy()
        
        # Variaciones específicas por personaje
        char_lower = character_name.lower()
        
        if 'creeper' in char_lower:
            # Creepers son rígidos
            variations['stiffness'] = 0.9
            variations['mechanical'] = True
            if 'speed' in variations:
                variations['speed'] *= 0.7  # Más lento
        
        elif 'chicken' in char_lower or 'pollo' in char_lower:
            # Pollos son nerviosos
            variations['nervousness'] = 0.8
            variations['quick_movements'] = True
            if 'speed' in variations:
                variations['speed'] *= 1.3  # Más rápido
        
        elif 'cow' in char_lower or 'vaca' in char_lower:
            # Vacas son pesadas
            variations['weight_factor'] = 1.5
            variations['slow_movements'] = True
            if 'speed' in variations:
                variations['speed'] *= 0.6  # Más lento
        
        # Aplicar preferencias del usuario
        creativity_factor = self.user_preferences['creativity']
        if creativity_factor > 0.7:
            # Usuario prefiere creatividad
            for key in variations:
                if isinstance(variations[key], (int, float)):
                    variations[key] *= (1 + random.uniform(-0.2, 0.2))
        
        return variations
    
    def generate_frames(self, pattern: Dict, frame_count: int, anatomy_type: str) -> List[Dict]:
        """Genera frames de animación"""
        frames = []
        
        for frame in range(frame_count):
            phase = (frame / frame_count) * 2 * math.pi
            frame_data = {}
            
            if anatomy_type == 'humanoid':
                frame_data = self.generate_humanoid_frame(phase, pattern)
            elif anatomy_type == 'quadruped':
                frame_data = self.generate_quadruped_frame(phase, pattern)
            elif anatomy_type == 'bird':
                frame_data = self.generate_bird_frame(phase, pattern)
            else:  # unique
                frame_data = self.generate_unique_frame(phase, pattern)
            
            frames.append(frame_data)
        
        return frames
    
    def generate_humanoid_frame(self, phase: float, pattern: Dict) -> Dict:
        """Genera frame para humanoide"""
        leg_range = pattern.get('leg_range', 45)
        arm_range = pattern.get('arm_range', 25)
        speed = pattern.get('speed', 1.0)
        
        # Aplicar modificadores especiales
        if pattern.get('mechanical', False):
            # Movimiento mecánico (Creeper)
            leg_angle = math.sin(phase * speed) * leg_range * 0.5  # Menos fluido
            arm_angle = 0  # Brazos rígidos
        else:
            # Movimiento natural
            leg_angle = math.sin(phase * speed) * leg_range
            arm_angle = math.sin(phase * speed + math.pi) * arm_range
        
        return {
            'right_leg': {'angle_x': leg_angle, 'angle_y': 0, 'angle_z': 0},
            'left_leg': {'angle_x': -leg_angle, 'angle_y': 0, 'angle_z': 0},
            'right_arm': {'angle_x': arm_angle, 'angle_y': 0, 'angle_z': 0},
            'left_arm': {'angle_x': -arm_angle, 'angle_y': 0, 'angle_z': 0},
            'body': {'angle_x': 0, 'angle_y': math.sin(phase * 2) * 2, 'angle_z': 0}
        }
    
    def generate_quadruped_frame(self, phase: float, pattern: Dict) -> Dict:
        """Genera frame para cuadrúpedo"""
        leg_range = pattern.get('leg_range', 30)
        body_sway = pattern.get('body_sway', 5)
        speed = pattern.get('speed', 0.8)
        
        # Patrón diagonal para cuadrúpedos
        front_right = math.sin(phase * speed) * leg_range
        back_left = math.sin(phase * speed) * leg_range
        front_left = math.sin(phase * speed + math.pi) * leg_range
        back_right = math.sin(phase * speed + math.pi) * leg_range
        
        return {
            'front_right_leg': {'angle_x': front_right, 'angle_y': 0, 'angle_z': 0},
            'front_left_leg': {'angle_x': front_left, 'angle_y': 0, 'angle_z': 0},
            'back_right_leg': {'angle_x': back_right, 'angle_y': 0, 'angle_z': 0},
            'back_left_leg': {'angle_x': back_left, 'angle_y': 0, 'angle_z': 0},
            'body': {'angle_x': math.sin(phase * 2) * body_sway, 'angle_y': 0, 'angle_z': math.sin(phase) * 2}
        }
    
    def generate_bird_frame(self, phase: float, pattern: Dict) -> Dict:
        """Genera frame para ave"""
        wing_range = pattern.get('wing_range', 60)
        leg_range = pattern.get('leg_range', 20)
        speed = pattern.get('speed', 1.2)
        
        wing_flap = math.sin(phase * speed * 2) * wing_range  # Aleteo más rápido
        
        frame_data = {
            'right_wing': {'angle_x': wing_flap, 'angle_y': math.cos(phase) * 15, 'angle_z': 0},
            'left_wing': {'angle_x': wing_flap, 'angle_y': -math.cos(phase) * 15, 'angle_z': 0},
            'body': {'angle_x': math.sin(phase * 0.5) * 5, 'angle_y': 0, 'angle_z': 0}
        }
        
        # Agregar movimiento de patas si está caminando
        if pattern.get('leg_range', 0) > 0:
            leg_movement = math.sin(phase * speed) * leg_range
            frame_data['right_leg'] = {'angle_x': leg_movement, 'angle_y': 0, 'angle_z': 0}
            frame_data['left_leg'] = {'angle_x': -leg_movement, 'angle_y': 0, 'angle_z': 0}
        
        return frame_data
    
    def generate_unique_frame(self, phase: float, pattern: Dict) -> Dict:
        """Genera frame para criaturas únicas"""
        stiffness = pattern.get('stiffness', 0.5)
        speed = pattern.get('speed', 1.0)
        
        # Movimiento muy limitado y rígido
        limited_movement = math.sin(phase * speed) * 10 * (1 - stiffness)
        
        return {
            'body': {'angle_x': 0, 'angle_y': limited_movement, 'angle_z': 0},
            'part1': {'angle_x': limited_movement * 0.5, 'angle_y': 0, 'angle_z': 0},
            'part2': {'angle_x': -limited_movement * 0.5, 'angle_y': 0, 'angle_z': 0}
        }
    
    def learn_from_feedback(self, rating: int, aspects: Dict):
        """Aprendizaje básico desde feedback"""
        if rating >= 4:  # Feedback positivo
            self.learning_factor *= 1.05  # Mejora gradual
            
            # Actualizar preferencias
            if 'fluidity' in aspects and aspects['fluidity'] >= 4:
                self.user_preferences['fluidity'] = min(1.0, self.user_preferences['fluidity'] + 0.1)
            
            if 'creativity' in aspects and aspects['creativity'] >= 4:
                self.user_preferences['creativity'] = min(1.0, self.user_preferences['creativity'] + 0.1)
        
        elif rating <= 2:  # Feedback negativo
            self.learning_factor *= 0.95  # Ajuste hacia abajo

class MineimatorExporter:
    """Exportador básico para Mine-imator"""
    
    def export_animation(self, animation_data: Dict, output_dir: str = "exports") -> str:
        """Exporta animación para Mine-imator"""
        os.makedirs(output_dir, exist_ok=True)
        
        # Preparar datos para Mine-imator
        export_data = {
            'project_name': f"{animation_data['character_name']}_{animation_data['command']}",
            'character': animation_data['character_name'],
            'animation_type': animation_data['command'],
            'total_frames': animation_data['total_frames'],
            'fps': 30,
            'keyframes': []
        }
        
        # Convertir frames a keyframes
        for frame_idx, frame in enumerate(animation_data['frames']):
            keyframe = {
                'frame': frame_idx,
                'time': frame_idx / 30.0,
                'parts': {}
            }
            
            for part_name, transform in frame.items():
                keyframe['parts'][part_name] = {
                    'rotation': {
                        'x': transform.get('angle_x', 0),
                        'y': transform.get('angle_y', 0),
                        'z': transform.get('angle_z', 0)
                    }
                }
            
            export_data['keyframes'].append(keyframe)
        
        # Guardar archivo
        filename = f"{export_data['project_name']}_mineimator.json"
        filepath = os.path.join(output_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2, ensure_ascii=False)
        
        return filepath

class PrototypeUI:
    """Interfaz de usuario para el prototipo"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🧠 Minecraft AI Animator - PROTOTIPO v1.0")
        self.root.geometry("800x600")
        
        # Componentes
        self.analyzer = CharacterAnalyzer()
        self.generator = SimpleAnimationGenerator()
        self.exporter = MineimatorExporter()
        
        # Variables
        self.current_character = None
        self.current_animation = None
        
        self.setup_ui()
    
    def setup_ui(self):
        """Configura la interfaz"""
        # Título
        title_label = tk.Label(self.root, text="🧠 MINECRAFT AI ANIMATOR - PROTOTIPO", 
                              font=('Arial', 16, 'bold'), fg='blue')
        title_label.pack(pady=10)
        
        # Panel de carga de personaje
        char_frame = tk.LabelFrame(self.root, text="📁 Cargar Personaje", font=('Arial', 12, 'bold'))
        char_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(char_frame, text="🔍 Seleccionar Estructura JSON", 
                 command=self.load_character, bg='lightblue', 
                 font=('Arial', 10)).pack(pady=5)
        
        self.char_info_label = tk.Label(char_frame, text="Ningún personaje cargado", 
                                       font=('Arial', 10))
        self.char_info_label.pack(pady=5)
        
        # Panel de generación
        gen_frame = tk.LabelFrame(self.root, text="🎬 Generar Animación", font=('Arial', 12, 'bold'))
        gen_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Comando de animación
        cmd_frame = tk.Frame(gen_frame)
        cmd_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(cmd_frame, text="Comando:", font=('Arial', 10)).pack(side=tk.LEFT)
        self.command_entry = tk.Entry(cmd_frame, font=('Arial', 10))
        self.command_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        self.command_entry.insert(0, "caminar")
        
        tk.Button(cmd_frame, text="🎬 GENERAR", command=self.generate_animation, 
                 bg='lime', font=('Arial', 10, 'bold')).pack(side=tk.RIGHT)
        
        # Información de animación
        self.anim_info_text = tk.Text(gen_frame, height=8, font=('Arial', 9))
        self.anim_info_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Panel de feedback
        feedback_frame = tk.LabelFrame(self.root, text="⭐ Feedback para IA", font=('Arial', 12, 'bold'))
        feedback_frame.pack(fill=tk.X, padx=10, pady=5)
        
        # Rating
        rating_frame = tk.Frame(feedback_frame)
        rating_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(rating_frame, text="Calificación:", font=('Arial', 10)).pack(side=tk.LEFT)
        self.rating_var = tk.IntVar(value=3)
        for i in range(1, 6):
            tk.Radiobutton(rating_frame, text=f"{i}⭐", variable=self.rating_var, 
                          value=i, font=('Arial', 9)).pack(side=tk.LEFT)
        
        tk.Button(rating_frame, text="📚 ENTRENAR IA", command=self.submit_feedback, 
                 bg='orange', font=('Arial', 10, 'bold')).pack(side=tk.RIGHT)
        
        # Panel de exportación
        export_frame = tk.LabelFrame(self.root, text="💾 Exportar para Mine-imator", font=('Arial', 12, 'bold'))
        export_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Button(export_frame, text="📤 EXPORTAR A MINE-IMATOR", 
                 command=self.export_animation, bg='lightgreen', 
                 font=('Arial', 10, 'bold')).pack(pady=5)
        
        self.export_info_label = tk.Label(export_frame, text="", font=('Arial', 9))
        self.export_info_label.pack()
    
    def load_character(self):
        """Carga estructura de personaje"""
        filename = filedialog.askopenfilename(
            title="Seleccionar estructura de personaje",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            analysis = self.analyzer.analyze_structure(filename)
            
            if analysis['analysis_success']:
                self.current_character = analysis
                info_text = f"✅ {analysis['character_name']} ({analysis['anatomy_type']}) - {analysis['total_parts']} partes"
                self.char_info_label.config(text=info_text, fg='green')
                messagebox.showinfo("Éxito", f"Personaje '{analysis['character_name']}' cargado correctamente!")
            else:
                self.char_info_label.config(text=f"❌ Error: {analysis.get('error', 'Unknown')}", fg='red')
                messagebox.showerror("Error", f"Error cargando personaje: {analysis.get('error', 'Unknown')}")
    
    def generate_animation(self):
        """Genera animación con IA"""
        if not self.current_character:
            messagebox.showwarning("Advertencia", "Primero carga un personaje")
            return
        
        command = self.command_entry.get().strip()
        if not command:
            messagebox.showwarning("Advertencia", "Ingresa un comando de animación")
            return
        
        # Generar animación
        self.current_animation = self.generator.generate_animation(
            self.current_character, command, frames=30
        )
        
        # Mostrar información
        info = f"""🎬 ANIMACIÓN GENERADA CON IA:

Personaje: {self.current_animation['character_name']}
Tipo: {self.current_animation['anatomy_type']}
Comando: {self.current_animation['command']}
Frames: {self.current_animation['total_frames']}
Generado por: {self.current_animation['generated_by']}

🧠 VARIACIONES IA APLICADAS:
"""
        
        for key, value in self.current_animation['variations_applied'].items():
            info += f"• {key}: {value}\n"
        
        info += f"\n✅ Animación lista para exportar a Mine-imator!"
        
        self.anim_info_text.delete(1.0, tk.END)
        self.anim_info_text.insert(1.0, info)
        
        messagebox.showinfo("Éxito", "¡Animación generada con IA!")
    
    def submit_feedback(self):
        """Envía feedback para entrenar la IA"""
        if not self.current_animation:
            messagebox.showwarning("Advertencia", "Primero genera una animación")
            return
        
        rating = self.rating_var.get()
        aspects = {'fluidity': rating, 'creativity': rating}  # Simplificado
        
        # IA aprende del feedback
        self.generator.learn_from_feedback(rating, aspects)
        
        messagebox.showinfo("IA Entrenada", 
                           f"¡IA aprendió de tu calificación de {rating}⭐!\n"
                           f"Factor de aprendizaje: {self.generator.learning_factor:.3f}")
    
    def export_animation(self):
        """Exporta animación para Mine-imator"""
        if not self.current_animation:
            messagebox.showwarning("Advertencia", "Primero genera una animación")
            return
        
        try:
            filepath = self.exporter.export_animation(self.current_animation)
            self.export_info_label.config(text=f"✅ Exportado: {filepath}", fg='green')
            messagebox.showinfo("Exportación Exitosa", 
                               f"Animación exportada para Mine-imator:\n{filepath}")
        except Exception as e:
            self.export_info_label.config(text=f"❌ Error: {e}", fg='red')
            messagebox.showerror("Error", f"Error exportando: {e}")
    
    def run(self):
        """Ejecuta la aplicación"""
        self.root.mainloop()

def main():
    """Función principal"""
    print("🚀 Iniciando Prototipo de IA para Mine-imator...")
    app = PrototypeUI()
    app.run()

if __name__ == "__main__":
    main()
```

### 3.2 Crear archivo de estructura de prueba
Crea `steve_test.json`:

```json
{
  "name": "Steve",
  "version": "1.0",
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
```

### 3.3 Crear estructura de Creeper para prueba
Crea `creeper_test.json`:

```json
{
  "name": "Creeper",
  "version": "1.0",
  "parts": [
    {
      "name": "body",
      "position": [0, 12, 0],
      "type": "pivot",
      "parts": [
        {
          "name": "head",
          "position": [0, 18, 0],
          "type": "pivot"
        },
        {
          "name": "front_right_leg",
          "position": [-3, 6, -3],
          "type": "pivot"
        },
        {
          "name": "front_left_leg",
          "position": [3, 6, -3],
          "type": "pivot"
        },
        {
          "name": "back_right_leg",
          "position": [-3, 6, 3],
          "type": "pivot"
        },
        {
          "name": "back_left_leg",
          "position": [3, 6, 3],
          "type": "pivot"
        }
      ]
    }
  ]
}
```

## 🧪 Paso 4: Ejecutar la Prueba

### 4.1 Ejecutar el prototipo
```bash
python test_prototype.py
```

### 4.2 Probar el flujo completo:

1. **Cargar Personaje**: 
   - Clic en "🔍 Seleccionar Estructura JSON"
   - Selecciona `steve_test.json` o `creeper_test.json`
   - Verifica que aparezca "✅ Steve (humanoid)" o "✅ Creeper (unique)"

2. **Generar Animación**:
   - Escribe comando: "caminar", "correr", "saltar"
   - Clic en "🎬 GENERAR"
   - Observa cómo la IA adapta la animación al tipo de personaje

3. **Entrenar la IA**:
   - Califica la animación (1-5 estrellas)
   - Clic en "📚 ENTRENAR IA"
   - La IA aprenderá de tu feedback

4. **Exportar**:
   - Clic en "📤 EXPORTAR A MINE-IMATOR"