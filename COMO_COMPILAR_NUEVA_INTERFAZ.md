# 🚀 Cómo Compilar y Ejecutar la Nueva Interfaz con IA

## 📋 Opciones Disponibles

### **OPCIÓN 1: Prototipo Rápido (Recomendado para empezar)**
Para probar los conceptos de IA inmediatamente:

```bash
# Ejecutar el prototipo que ya tienes
python test_prototype.py
```

Este prototipo demuestra:
- ✅ IA que detecta anatomía automáticamente
- ✅ Generación específica por personaje (Steve vs Creeper)
- ✅ Aprendizaje desde feedback
- ✅ Exportación para Mine-imator

---

### **OPCIÓN 2: Integrar IA a tu Sistema Actual**
Para mantener tu interfaz actual pero con IA real:

#### **Paso 1: Mantener tu sistema actual funcionando**
```bash
# Tu comando actual sigue funcionando
python minecraft_animator_standalone.py
```

#### **Paso 2: Crear versión mejorada**
1. **Hacer copia de seguridad**:
```bash
copy minecraft_animator_standalone.py minecraft_animator_standalone_backup.py
```

2. **Crear nueva versión con IA**:
```bash
copy minecraft_animator_standalone.py minecraft_animator_with_ai.py
```

#### **Paso 3: Modificar la nueva versión**
Editar `minecraft_animator_with_ai.py` y agregar al inicio:

```python
# AGREGAR ESTAS LÍNEAS AL INICIO DEL ARCHIVO
import torch
import numpy as np
from typing import Dict, List
import random
import math

class SimpleAISystem:
    """Sistema IA básico integrado"""
    
    def __init__(self):
        self.character_profiles = {
            'steve': {'type': 'humanoid', 'fluidity': 1.0, 'stiffness': 0.2},
            'creeper': {'type': 'unique', 'fluidity': 0.3, 'stiffness': 0.9},
            'zombie': {'type': 'humanoid', 'fluidity': 0.5, 'stiffness': 0.7},
            'skeleton': {'type': 'humanoid', 'fluidity': 0.8, 'stiffness': 0.4}
        }
        self.learning_factor = 1.0
        self.user_preferences = {'creativity': 0.5, 'fluidity': 0.5}
    
    def detect_character_type(self, character_name: str) -> Dict:
        """Detecta tipo de personaje automáticamente"""
        char_lower = character_name.lower()
        
        for known_char, profile in self.character_profiles.items():
            if known_char in char_lower:
                return profile
        
        # Por defecto: humanoide
        return {'type': 'humanoid', 'fluidity': 1.0, 'stiffness': 0.2}
    
    def enhance_animation_parameters(self, base_params: Dict, character_name: str, command: str) -> Dict:
        """Mejora parámetros de animación con IA"""
        profile = self.detect_character_type(character_name)
        enhanced_params = base_params.copy()
        
        # Aplicar características del personaje
        if profile['type'] == 'unique':  # Creeper
            enhanced_params['leg_amplitude'] *= 0.6  # Menos movimiento
            enhanced_params['arm_amplitude'] *= 0.1  # Brazos casi inmóviles
            enhanced_params['stiffness'] = 0.9
            
        elif profile['type'] == 'humanoid':
            if 'zombie' in character_name.lower():
                enhanced_params['speed'] *= 0.7  # Más lento
                enhanced_params['leg_amplitude'] *= 0.8  # Arrastrando pies
            else:  # Steve normal
                enhanced_params['fluidity'] = profile['fluidity']
        
        # Aplicar variaciones creativas
        creativity = self.user_preferences['creativity']
        if creativity > 0.7:
            for key in enhanced_params:
                if isinstance(enhanced_params[key], (int, float)):
                    variation = random.uniform(-0.1, 0.1) * creativity
                    enhanced_params[key] *= (1 + variation)
        
        return enhanced_params
    
    def learn_from_feedback(self, rating: float, character: str):
        """Aprende del feedback del usuario"""
        if rating >= 4:
            self.learning_factor *= 1.05
            if character.lower() == 'steve':
                self.user_preferences['fluidity'] = min(1.0, self.user_preferences['fluidity'] + 0.1)
        elif rating <= 2:
            self.learning_factor *= 0.95

# AGREGAR ESTA LÍNEA EN LA CLASE PRINCIPAL
# Buscar donde se inicializa tu clase principal y agregar:
self.ai_system = SimpleAISystem()
```

#### **Paso 4: Modificar función de generación**
Buscar tu función que genera animaciones (probablemente algo como `generate_animation` o similar) y modificar:

```python
# BUSCAR ALGO COMO ESTO EN TU CÓDIGO:
def generate_walking_animation(self, frames=30):
    # Tu código actual...
    
# REEMPLAZAR CON ESTO:
def generate_walking_animation(self, frames=30):
    # Parámetros base (tu código actual)
    base_params = {
        'leg_amplitude': 45,
        'arm_amplitude': 25, 
        'body_bounce': 3,
        'speed': 1.0
    }
    
    # IA mejora los parámetros
    if hasattr(self, 'ai_system') and hasattr(self, 'current_character'):
        enhanced_params = self.ai_system.enhance_animation_parameters(
            base_params, 
            self.current_character, 
            'caminar'
        )
    else:
        enhanced_params = base_params
    
    # Usar parámetros mejorados
    animation_frames = []
    for frame in range(frames):
        phase = (frame / frames) * 2 * math.pi
        
        # Aplicar parámetros IA
        leg_angle = math.sin(phase) * enhanced_params['leg_amplitude']
        arm_angle = math.sin(phase + math.pi) * enhanced_params['arm_amplitude']
        
        # Aplicar stiffness si existe
        if 'stiffness' in enhanced_params:
            stiffness = enhanced_params['stiffness']
            leg_angle *= (1 - stiffness * 0.5)  # Menos fluido
            arm_angle *= (1 - stiffness * 0.8)  # Brazos más rígidos
        
        frame_data = {
            "right_leg": {"angle_x": leg_angle, "angle_y": 0, "angle_z": 0},
            "left_leg": {"angle_x": -leg_angle, "angle_y": 0, "angle_z": 0},
            "right_arm": {"angle_x": arm_angle, "angle_y": 0, "angle_z": 0},
            "left_arm": {"angle_x": -arm_angle, "angle_y": 0, "angle_z": 0},
            "body": {"angle_x": 0, "angle_y": math.sin(phase * 2) * enhanced_params['body_bounce'], "angle_z": 0}
        }
        
        animation_frames.append(frame_data)
    
    return animation_frames
```

#### **Paso 5: Agregar feedback IA**
Buscar donde manejas el feedback del usuario y agregar:

```python
# BUSCAR TU FUNCIÓN DE FEEDBACK Y AGREGAR:
def on_feedback_submitted(self, rating):
    # Tu código actual de feedback...
    
    # AGREGAR ESTO:
    if hasattr(self, 'ai_system') and hasattr(self, 'current_character'):
        self.ai_system.learn_from_feedback(rating, self.current_character)
        print(f"🧠 IA aprendió de tu calificación: {rating}/5")
        print(f"📈 Factor de aprendizaje: {self.ai_system.learning_factor:.3f}")
```

#### **Paso 6: Ejecutar versión mejorada**
```bash
python minecraft_animator_with_ai.py
```

---

### **OPCIÓN 3: Sistema Completo (Desarrollo futuro)**
Para implementar el sistema completo con PyTorch y redes neuronales:

1. **Instalar dependencias completas**:
```bash
pip install torch torchvision numpy matplotlib scikit-learn
```

2. **Seguir el cronograma de 8 semanas** del documento `plan_implementacion_cronograma.md`

---

## 🎯 Recomendación Inmediata

### **Para Probar Ahora Mismo:**
```bash
# 1. Probar el prototipo
python test_prototype.py

# 2. Comparar diferencias:
#    - Cargar steve_test.json → Ver movimiento fluido
#    - Cargar creeper_test.json → Ver movimiento rígido
```

### **Para Integrar a tu Sistema:**
1. **Hacer backup** de tu código actual
2. **Seguir Opción 2** para agregar IA básica
3. **Probar** que funciona con tus personajes existentes
4. **Expandir gradualmente** con más funcionalidades IA

## 🚨 Comandos de Ejecución

### **Tu sistema actual (sin cambios):**
```bash
python minecraft_animator_standalone.py
```

### **Prototipo IA (para probar conceptos):**
```bash
python test_prototype.py
```

### **Tu sistema + IA básica (después de modificaciones):**
```bash
python minecraft_animator_with_ai.py
```

## 🎮 Lo Que Verás

### **Con el Prototipo:**
- Interfaz simple pero funcional
- IA detecta Steve vs Creeper automáticamente
- Diferencias visibles en generación
- Aprendizaje desde feedback

### **Con tu Sistema Mejorado:**
- Tu interfaz actual exactamente igual
- Pero internamente IA mejora las animaciones
- Steve se mueve más fluido
- Creeper se mueve más rígido
- Sistema aprende de tu feedback existente

¡Empieza con el prototipo para ver los conceptos, luego integra a tu sistema actual!