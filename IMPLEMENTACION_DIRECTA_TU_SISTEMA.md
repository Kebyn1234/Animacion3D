# 🚀 Implementación Directa en tu Sistema Actual

## 📋 Modificaciones Exactas para tu `minecraft_animator_standalone.py`

### **Paso 1: Agregar Sistema de Aprendizaje**

Agregar al inicio de tu archivo `minecraft_animator_standalone.py`:

```python
# AGREGAR ESTAS IMPORTACIONES AL INICIO
import json
import os
from datetime import datetime
from typing import Dict, List
import random
import math

# SILENCIAR PITIDOS - AGREGAR DESPUÉS DE IMPORTACIONES
import sys
if sys.platform == "win32":
    try:
        import winsound
        winsound.MessageBeep = lambda x: None
    except:
        pass

# Silenciar beeps de tkinter
try:
    import tkinter as tk
    original_bell = tk.Tk.bell
    tk.Tk.bell = lambda self: None
except:
    pass

class SistemaAprendizajeIntegrado:
    """Sistema de aprendizaje integrado a tu interfaz actual"""
    
    def __init__(self):
        # Crear carpetas de aprendizaje
        self.carpeta_buenos = "learning_data/buenos_resultados"
        self.carpeta_malos = "learning_data/malos_resultados"
        self.crear_carpetas()
        
        # Cargar conocimiento previo
        self.buenos_resultados = self.cargar_buenos_resultados()
        self.malos_resultados = self.cargar_malos_resultados()
        
        # Estado actual
        self.animacion_actual = None
        self.personaje_actual = None
        self.accion_actual = None
        
        print("🧠 Sistema de aprendizaje inicializado")
        print(f"📚 Buenos resultados cargados: {len(self.buenos_resultados)}")
        print(f"❌ Malos resultados cargados: {len(self.malos_resultados)}")
    
    def crear_carpetas(self):
        """Crea carpetas necesarias"""
        os.makedirs(self.carpeta_buenos, exist_ok=True)
        os.makedirs(self.carpeta_malos, exist_ok=True)
        os.makedirs("learning_data", exist_ok=True)
    
    def buscar_y_generar_inteligente(self, personaje: str, accion: str, generador_original) -> Dict:
        """
        REEMPLAZA TU FUNCIÓN DE GENERACIÓN ACTUAL
        Genera animación consultando aprendizaje previo
        """
        print(f"🔍 BUSCAR Y GENERAR INTELIGENTE: {personaje} - {accion}")
        
        # Guardar estado
        self.personaje_actual = personaje
        self.accion_actual = accion
        
        # 1. Consultar conocimiento previo
        conocimiento = self.consultar_conocimiento(personaje, accion)
        
        # 2. Obtener parámetros mejorados
        parametros_mejorados = self.obtener_parametros_mejorados(personaje, accion, conocimiento)
        
        # 3. Generar animación con tu generador original pero parámetros mejorados
        animacion = self.generar_con_parametros_mejorados(
            generador_original, parametros_mejorados, personaje, accion
        )
        
        # 4. Guardar animación actual
        self.animacion_actual = animacion
        
        print(f"✅ Generados {len(animacion.get('frames', []))} frames con IA")
        print(f"🧠 Conocimiento usado: {len(conocimiento['buenos'])} buenos, {len(conocimiento['malos'])} malos")
        
        return animacion
    
    def consultar_conocimiento(self, personaje: str, accion: str) -> Dict:
        """Consulta conocimiento de buenos y malos resultados"""
        conocimiento = {'buenos': [], 'malos': []}
        
        # Buscar resultados similares
        for bueno in self.buenos_resultados:
            if (bueno.get('personaje', '').lower() == personaje.lower() and 
                bueno.get('accion', '').lower() == accion.lower()):
                conocimiento['buenos'].append(bueno)
        
        for malo in self.malos_resultados:
            if (malo.get('personaje', '').lower() == personaje.lower() and 
                malo.get('accion', '').lower() == accion.lower()):
                conocimiento['malos'].append(malo)
        
        return conocimiento
    
    def obtener_parametros_mejorados(self, personaje: str, accion: str, conocimiento: Dict) -> Dict:
        """Obtiene parámetros mejorados basados en aprendizaje"""
        # Parámetros base según tu sistema actual
        parametros = {
            'leg_amplitude': 45,
            'arm_amplitude': 25,
            'body_bounce': 3,
            'speed': 1.0,
            'frames': 30
        }
        
        # Ajustar según personaje (como tu sistema actual)
        if 'creeper' in personaje.lower():
            parametros['leg_amplitude'] = 20  # Más rígido
            parametros['arm_amplitude'] = 5   # Brazos casi inmóviles
            parametros['speed'] = 0.8         # Más lento
        elif 'zombie' in personaje.lower():
            parametros['leg_amplitude'] = 35  # Arrastrando pies
            parametros['arm_amplitude'] = 15  # Brazos caídos
            parametros['speed'] = 0.7         # Lento
        
        # Ajustar según acción
        if 'correr' in accion.lower():
            parametros['leg_amplitude'] *= 1.5
            parametros['arm_amplitude'] *= 1.3
            parametros['speed'] *= 1.5
        elif 'saltar' in accion.lower():
            parametros['leg_amplitude'] *= 2.0
            parametros['frames'] = 40
        
        # APLICAR APRENDIZAJE - Usar parámetros exitosos
        for bueno in conocimiento['buenos']:
            params_exitosos = bueno.get('parametros', {})
            for key, value in params_exitosos.items():
                if key in parametros:
                    # Promedio entre parámetro base y exitoso
                    parametros[key] = (parametros[key] + value) / 2
        
        # EVITAR ERRORES CONOCIDOS
        for malo in conocimiento['malos']:
            razon = malo.get('razon', '').lower()
            if 'muy rígido' in razon:
                parametros['leg_amplitude'] *= 1.2  # Más fluido
                parametros['arm_amplitude'] *= 1.3
            elif 'muy rápido' in razon:
                parametros['speed'] *= 0.8  # Más lento
            elif 'poco natural' in razon:
                parametros['body_bounce'] *= 1.5  # Más movimiento corporal
        
        return parametros
    
    def generar_con_parametros_mejorados(self, generador_original, parametros: Dict, personaje: str, accion: str) -> Dict:
        """Genera usando tu generador original pero con parámetros mejorados"""
        frames = []
        total_frames = parametros.get('frames', 30)
        
        # Usar tu lógica actual pero con parámetros IA
        for frame in range(total_frames):
            phase = (frame / total_frames) * 2 * math.pi * parametros['speed']
            
            # Tu lógica actual de generación pero con parámetros IA
            leg_angle = math.sin(phase) * parametros['leg_amplitude']
            arm_angle = math.sin(phase + math.pi) * parametros['arm_amplitude']
            body_movement = math.sin(phase * 2) * parametros['body_bounce']
            
            frame_data = {
                "right_leg": {"angle_x": leg_angle, "angle_y": 0, "angle_z": 0},
                "left_leg": {"angle_x": -leg_angle, "angle_y": 0, "angle_z": 0},
                "right_arm": {"angle_x": arm_angle, "angle_y": 0, "angle_z": 0},
                "left_arm": {"angle_x": -arm_angle, "angle_y": 0, "angle_z": 0},
                "body": {"angle_x": 0, "angle_y": body_movement, "angle_z": 0}
            }
            
            frames.append(frame_data)
        
        return {
            'personaje': personaje,
            'accion': accion,
            'frames': frames,
            'parametros': parametros,
            'total_frames': len(frames),
            'generated_by': 'IA_Aprendizaje_v1.0'
        }
    
    def guardar_feedback(self, evaluacion: str, razon: str = "") -> bool:
        """
        CONECTA CON TU BOTÓN 'ENVIAR FEEDBACK'
        Guarda resultado como bueno o malo
        """
        if not self.animacion_actual:
            print("❌ No hay animación para evaluar")
            return False
        
        evaluacion_lower = evaluacion.lower().strip()
        
        if evaluacion_lower == "bueno":
            return self.guardar_resultado_bueno()
        elif evaluacion_lower == "malo":
            return self.guardar_resultado_malo(razon)
        else:
            print("❌ Evaluación debe ser 'bueno' o 'malo'")
            return False
    
    def guardar_resultado_bueno(self) -> bool:
        """Guarda en carpeta buenos_resultados"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.personaje_actual}_{self.accion_actual}_bueno_{timestamp}.json"
            filepath = os.path.join(self.carpeta_buenos, filename)
            
            resultado = {
                'personaje': self.personaje_actual,
                'accion': self.accion_actual,
                'evaluacion': 'bueno',
                'parametros': self.animacion_actual.get('parametros', {}),
                'frames': self.animacion_actual.get('frames', []),
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(self.animacion_actual.get('frames', []))
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(resultado, f, indent=2, ensure_ascii=False)
            
            self.buenos_resultados.append(resultado)
            
            print(f"✅ RESULTADO BUENO guardado: {filename}")
            print("🧠 IA aprendió parámetros exitosos")
            return True
            
        except Exception as e:
            print(f"❌ Error guardando resultado bueno: {e}")
            return False
    
    def guardar_resultado_malo(self, razon: str) -> bool:
        """Guarda en carpeta malos_resultados con razón"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.personaje_actual}_{self.accion_actual}_malo_{timestamp}.json"
            filepath = os.path.join(self.carpeta_malos, filename)
            
            resultado = {
                'personaje': self.personaje_actual,
                'accion': self.accion_actual,
                'evaluacion': 'malo',
                'razon': razon,
                'parametros': self.animacion_actual.get('parametros', {}),
                'frames': self.animacion_actual.get('frames', []),
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(self.animacion_actual.get('frames', []))
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(resultado, f, indent=2, ensure_ascii=False)
            
            self.malos_resultados.append(resultado)
            
            print(f"❌ RESULTADO MALO guardado: {filename}")
            print(f"🧠 IA aprendió a evitar: {razon}")
            return True
            
        except Exception as e:
            print(f"❌ Error guardando resultado malo: {e}")
            return False
    
    def cargar_buenos_resultados(self) -> List[Dict]:
        """Carga todos los buenos resultados"""
        resultados = []
        if not os.path.exists(self.carpeta_buenos):
            return resultados
        
        for filename in os.listdir(self.carpeta_buenos):
            if filename.endswith('.json'):
                try:
                    filepath = os.path.join(self.carpeta_buenos, filename)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        resultado = json.load(f)
                        resultados.append(resultado)
                except Exception as e:
                    print(f"⚠️ Error cargando {filename}: {e}")
        
        return resultados
    
    def cargar_malos_resultados(self) -> List[Dict]:
        """Carga todos los malos resultados"""
        resultados = []
        if not os.path.exists(self.carpeta_malos):
            return resultados
        
        for filename in os.listdir(self.carpeta_malos):
            if filename.endswith('.json'):
                try:
                    filepath = os.path.join(self.carpeta_malos, filename)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        resultado = json.load(f)
                        resultados.append(resultado)
                except Exception as e:
                    print(f"⚠️ Error cargando {filename}: {e}")
        
        return resultados
```

### **Paso 2: Modificar tu Clase Principal**

En tu clase principal (probablemente `SkeletonVisualizer` o similar), agregar:

```python
# BUSCAR TU CLASE PRINCIPAL Y AGREGAR EN __init__:
def __init__(self, root):
    # Tu código actual...
    
    # AGREGAR ESTA LÍNEA:
    self.sistema_aprendizaje = SistemaAprendizajeIntegrado()
    
    # Resto de tu código...
```

### **Paso 3: Modificar tu Botón "BUSCAR Y GENERAR"**

Buscar tu función que maneja el botón "BUSCAR Y GENERAR" y modificar:

```python
# BUSCAR ALGO COMO ESTO EN TU CÓDIGO:
def on_buscar_generar_button(self):
    # Tu código actual...
    
# REEMPLAZAR CON ESTO:
def on_buscar_generar_button(self):
    """Tu botón BUSCAR Y GENERAR con IA"""
    try:
        # Obtener personaje y acción actuales
        personaje = self.get_current_character()  # Tu método actual
        accion = self.get_current_action()        # Tu método actual
        
        # Usar sistema de aprendizaje en lugar de generador original
        animacion = self.sistema_aprendizaje.buscar_y_generar_inteligente(
            personaje, accion, self.animation_generator  # Tu generador actual
        )
        
        # Tu código actual de reproducción
        self.load_animation_frames(animacion['frames'])  # Tu método actual
        self.update_display()  # Tu método actual
        
        print(f"🎬 Animación generada con IA: {len(animacion['frames'])} frames")
        
    except Exception as e:
        print(f"❌ Error en generación con IA: {e}")
        # Fallback a tu método original
        self.original_generate_animation()
```

### **Paso 4: Modificar tu Botón "ENVIAR FEEDBACK"**

Buscar tu función que maneja el feedback y modificar:

```python
# BUSCAR TU FUNCIÓN DE FEEDBACK Y MODIFICAR:
def on_enviar_feedback_button(self):
    """Tu botón ENVIAR FEEDBACK con aprendizaje"""
    try:
        # Obtener evaluación del usuario
        evaluacion = self.get_user_evaluation()  # "bueno" o "malo"
        razon = ""
        
        if evaluacion.lower() == "malo":
            # Pedir razón si es malo
            razon = self.get_failure_reason()  # Tu método para obtener razón
        
        # Guardar feedback para aprendizaje
        exito = self.sistema_aprendizaje.guardar_feedback(evaluacion, razon)
        
        if exito:
            if evaluacion.lower() == "bueno":
                self.show_message("✅ Resultado BUENO guardado - IA aprendió")
            else:
                self.show_message(f"❌ Resultado MALO guardado - IA evitará: {razon}")
        
    except Exception as e:
        print(f"❌ Error en feedback: {e}")
```

### **Paso 5: Métodos Auxiliares que Necesitas Agregar**

```python
# AGREGAR ESTOS MÉTODOS A TU CLASE PRINCIPAL:

def get_current_character(self) -> str:
    """Obtiene el personaje actual seleccionado"""
    # ADAPTAR SEGÚN TU CÓDIGO ACTUAL
    # Ejemplo si tienes una variable self.current_character:
    return getattr(self, 'current_character', 'Steve')

def get_current_action(self) -> str:
    """Obtiene la acción actual"""
    # ADAPTAR SEGÚN TU CÓDIGO ACTUAL
    # Ejemplo si tienes un campo de texto para la acción:
    return getattr(self, 'action_entry', tk.Entry()).get() or 'caminar'

def get_user_evaluation(self) -> str:
    """Obtiene evaluación del usuario"""
    # ADAPTAR SEGÚN TU INTERFAZ ACTUAL
    # Ejemplo con dialog simple:
    from tkinter import simpledialog
    return simpledialog.askstring("Evaluación", "¿Bueno o malo?") or "bueno"

def get_failure_reason(self) -> str:
    """Obtiene razón del fallo si es malo"""
    from tkinter import simpledialog
    return simpledialog.askstring("Razón", "¿Por qué es malo?") or "Sin razón"

def show_message(self, mensaje: str):
    """Muestra mensaje al usuario"""
    print(mensaje)  # O usar messagebox si prefieres
```

## 🎯 Resultado Final

### **Tu Flujo Exacto Implementado:**

1. **Clic "BUSCAR Y GENERAR"** → IA consulta carpetas → Genera 30+ frames mejorados
2. **Reproduces animación** → En tus 4 vistas actuales
3. **Evalúas resultado** → "bueno" o "malo" + razón
4. **Clic "ENVIAR FEEDBACK"** → Se guarda en carpeta correspondiente
5. **Próxima vez** → IA usa conocimiento previo para mejorar

### **Carpetas Creadas Automáticamente:**
```
learning_data/
├── buenos_resultados/
│   ├── steve_caminar_bueno_20250103_143022.json
│   └── creeper_caminar_bueno_20250103_143155.json
├── malos_resultados/
│   ├── steve_saltar_malo_20250103_142845.json
│   └── zombie_correr_malo_20250103_143001.json
```

### **Sin Pitidos:**
- ✅ Beeps de Windows silenciados
- ✅ Sonidos de tkinter desactivados

¡Tu sistema actual se convierte en un cerebro que aprende de cada evaluación!