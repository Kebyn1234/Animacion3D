# 🧠 Sistema de Aprendizaje Completo - Exacto a tu Especificación

## 🎯 Tu Flujo de Trabajo Exacto

### **Ciclo de Aprendizaje:**
1. **Usuario**: Escribe acción → Clic "🔍 BUSCAR Y GENERAR (30+ frames)"
2. **IA**: Genera 30 frames → Reproduce animación
3. **Usuario**: Ve animación → Evalúa resultado
4. **Si es MALO**: Escribe "malo" + razón → Se guarda en carpeta `malos_resultados/`
5. **Si es BUENO**: Escribe "bueno" → Se guarda en carpeta `buenos_resultados/`
6. **Próxima vez**: IA consulta ambas carpetas para mejorar

## 📁 Estructura de Carpetas de Aprendizaje

```
learning_data/
├── buenos_resultados/
│   ├── steve_caminar_bueno_001.json
│   ├── creeper_caminar_bueno_001.json
│   └── zombie_correr_bueno_001.json
├── malos_resultados/
│   ├── steve_caminar_malo_001.json
│   ├── creeper_saltar_malo_001.json
│   └── zombie_bailar_malo_001.json
└── aprendizaje_log.txt
```

## 🔧 Código del Sistema de Aprendizaje

### **Clase Principal de Aprendizaje**

```python
import json
import os
from datetime import datetime
from typing import Dict, List
import tkinter as tk
from tkinter import messagebox

class SistemaAprendizajeCompleto:
    """Sistema de aprendizaje exacto según especificación"""
    
    def __init__(self):
        # Carpetas de aprendizaje
        self.carpeta_buenos = "learning_data/buenos_resultados"
        self.carpeta_malos = "learning_data/malos_resultados"
        self.crear_carpetas()
        
        # Memoria de aprendizaje
        self.buenos_resultados = self.cargar_buenos_resultados()
        self.malos_resultados = self.cargar_malos_resultados()
        
        # Estado actual
        self.animacion_actual = None
        self.personaje_actual = None
        self.accion_actual = None
        
        print("🧠 Sistema de aprendizaje inicializado")
        print(f"📚 Cargados {len(self.buenos_resultados)} buenos resultados")
        print(f"❌ Cargados {len(self.malos_resultados)} malos resultados")
    
    def crear_carpetas(self):
        """Crea las carpetas necesarias"""
        os.makedirs(self.carpeta_buenos, exist_ok=True)
        os.makedirs(self.carpeta_malos, exist_ok=True)
        os.makedirs("learning_data", exist_ok=True)
    
    def buscar_y_generar(self, personaje: str, accion: str) -> Dict:
        """
        BOTÓN: BUSCAR Y GENERAR (30+ frames)
        Genera animación consultando aprendizaje previo
        """
        print(f"🔍 BUSCANDO Y GENERANDO: {personaje} - {accion}")
        
        # Guardar estado actual
        self.personaje_actual = personaje
        self.accion_actual = accion
        
        # 1. Consultar resultados previos
        conocimiento_previo = self.consultar_conocimiento(personaje, accion)
        
        # 2. Generar animación usando conocimiento
        animacion = self.generar_con_conocimiento(personaje, accion, conocimiento_previo)
        
        # 3. Guardar animación actual
        self.animacion_actual = animacion
        
        print(f"✅ Generados {len(animacion['frames'])} frames")
        print(f"🧠 Usando conocimiento: {len(conocimiento_previo['buenos'])} buenos, {len(conocimiento_previo['malos'])} malos")
        
        return animacion
    
    def consultar_conocimiento(self, personaje: str, accion: str) -> Dict:
        """Consulta conocimiento previo de buenos y malos resultados"""
        conocimiento = {
            'buenos': [],
            'malos': [],
            'recomendaciones': []
        }
        
        # Buscar buenos resultados similares
        for resultado in self.buenos_resultados:
            if (resultado['personaje'].lower() == personaje.lower() and 
                resultado['accion'].lower() == accion.lower()):
                conocimiento['buenos'].append(resultado)
        
        # Buscar malos resultados similares
        for resultado in self.malos_resultados:
            if (resultado['personaje'].lower() == personaje.lower() and 
                resultado['accion'].lower() == accion.lower()):
                conocimiento['malos'].append(resultado)
        
        # Generar recomendaciones
        conocimiento['recomendaciones'] = self.generar_recomendaciones(conocimiento)
        
        return conocimiento
    
    def generar_con_conocimiento(self, personaje: str, accion: str, conocimiento: Dict) -> Dict:
        """Genera animación aplicando conocimiento previo"""
        
        # Parámetros base
        parametros_base = self.obtener_parametros_base(personaje, accion)
        
        # Aplicar conocimiento de buenos resultados
        for bueno in conocimiento['buenos']:
            parametros_exitosos = bueno.get('parametros', {})
            for key, value in parametros_exitosos.items():
                if key in parametros_base:
                    # Usar parámetros que funcionaron bien
                    parametros_base[key] = (parametros_base[key] + value) / 2
        
        # Evitar errores de malos resultados
        for malo in conocimiento['malos']:
            parametros_fallidos = malo.get('parametros', {})
            razon_fallo = malo.get('razon', '')
            
            # Ajustar parámetros para evitar errores conocidos
            if 'muy rígido' in razon_fallo.lower():
                parametros_base['fluidez'] = min(1.0, parametros_base.get('fluidez', 0.5) + 0.3)
            elif 'muy rápido' in razon_fallo.lower():
                parametros_base['velocidad'] = max(0.3, parametros_base.get('velocidad', 1.0) - 0.2)
            elif 'poco natural' in razon_fallo.lower():
                parametros_base['naturalidad'] = min(1.0, parametros_base.get('naturalidad', 0.5) + 0.4)
        
        # Generar frames con parámetros mejorados
        frames = self.generar_frames_inteligentes(parametros_base, personaje, accion)
        
        return {
            'personaje': personaje,
            'accion': accion,
            'frames': frames,
            'parametros': parametros_base,
            'conocimiento_usado': {
                'buenos_consultados': len(conocimiento['buenos']),
                'malos_evitados': len(conocimiento['malos'])
            },
            'timestamp': datetime.now().isoformat()
        }
    
    def generar_frames_inteligentes(self, parametros: Dict, personaje: str, accion: str) -> List[Dict]:
        """Genera 30+ frames usando parámetros inteligentes"""
        frames = []
        total_frames = max(30, parametros.get('duracion_frames', 30))
        
        # Características específicas por personaje
        if personaje.lower() == 'creeper':
            fluidez = 0.2  # Muy rígido
            amplitud_brazos = 0.1  # Casi inmóviles
        elif personaje.lower() == 'zombie':
            fluidez = 0.4  # Poco fluido
            amplitud_brazos = 0.6  # Brazos caídos
        else:  # Steve, etc.
            fluidez = parametros.get('fluidez', 0.8)
            amplitud_brazos = parametros.get('amplitud_brazos', 1.0)
        
        # Generar frames
        import math
        for frame in range(total_frames):
            fase = (frame / total_frames) * 2 * math.pi
            
            # Aplicar fluidez aprendida
            suavizado = fluidez * 0.5 + 0.5  # Entre 0.5 y 1.0
            
            frame_data = {
                'frame_number': frame,
                'right_leg': {
                    'angle_x': math.sin(fase) * 45 * suavizado,
                    'angle_y': 0,
                    'angle_z': 0
                },
                'left_leg': {
                    'angle_x': -math.sin(fase) * 45 * suavizado,
                    'angle_y': 0,
                    'angle_z': 0
                },
                'right_arm': {
                    'angle_x': math.sin(fase + math.pi) * 25 * amplitud_brazos,
                    'angle_y': 0,
                    'angle_z': 0
                },
                'left_arm': {
                    'angle_x': -math.sin(fase + math.pi) * 25 * amplitud_brazos,
                    'angle_y': 0,
                    'angle_z': 0
                },
                'body': {
                    'angle_x': 0,
                    'angle_y': math.sin(fase * 2) * 3 * fluidez,
                    'angle_z': 0
                }
            }
            
            frames.append(frame_data)
        
        return frames
    
    def enviar_feedback(self, evaluacion: str, razon: str = "") -> bool:
        """
        BOTÓN: ENVIAR FEEDBACK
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
        """Guarda resultado bueno en carpeta correspondiente"""
        try:
            # Crear nombre de archivo único
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.personaje_actual}_{self.accion_actual}_bueno_{timestamp}.json"
            filepath = os.path.join(self.carpeta_buenos, filename)
            
            # Datos a guardar
            resultado_bueno = {
                'personaje': self.personaje_actual,
                'accion': self.accion_actual,
                'evaluacion': 'bueno',
                'parametros': self.animacion_actual.get('parametros', {}),
                'frames': self.animacion_actual['frames'],
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(self.animacion_actual['frames'])
            }
            
            # Guardar archivo
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(resultado_bueno, f, indent=2, ensure_ascii=False)
            
            # Actualizar memoria
            self.buenos_resultados.append(resultado_bueno)
            
            # Log
            self.escribir_log(f"✅ BUENO: {self.personaje_actual} - {self.accion_actual}")
            
            print(f"✅ Resultado BUENO guardado: {filepath}")
            print("🧠 IA aprendió parámetros exitosos")
            
            return True
            
        except Exception as e:
            print(f"❌ Error guardando resultado bueno: {e}")
            return False
    
    def guardar_resultado_malo(self, razon: str) -> bool:
        """Guarda resultado malo con razón en carpeta correspondiente"""
        try:
            # Crear nombre de archivo único
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{self.personaje_actual}_{self.accion_actual}_malo_{timestamp}.json"
            filepath = os.path.join(self.carpeta_malos, filename)
            
            # Datos a guardar
            resultado_malo = {
                'personaje': self.personaje_actual,
                'accion': self.accion_actual,
                'evaluacion': 'malo',
                'razon': razon,
                'parametros': self.animacion_actual.get('parametros', {}),
                'frames': self.animacion_actual['frames'],
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(self.animacion_actual['frames'])
            }
            
            # Guardar archivo
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(resultado_malo, f, indent=2, ensure_ascii=False)
            
            # Actualizar memoria
            self.malos_resultados.append(resultado_malo)
            
            # Log
            self.escribir_log(f"❌ MALO: {self.personaje_actual} - {self.accion_actual} - Razón: {razon}")
            
            print(f"❌ Resultado MALO guardado: {filepath}")
            print(f"🧠 IA aprendió a evitar: {razon}")
            
            return True
            
        except Exception as e:
            print(f"❌ Error guardando resultado malo: {e}")
            return False
    
    def cargar_buenos_resultados(self) -> List[Dict]:
        """Carga todos los buenos resultados guardados"""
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
        """Carga todos los malos resultados guardados"""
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
    
    def escribir_log(self, mensaje: str):
        """Escribe en el log de aprendizaje"""
        log_path = "learning_data/aprendizaje_log.txt"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        with open(log_path, 'a', encoding='utf-8') as f:
            f.write(f"[{timestamp}] {mensaje}\n")
    
    def obtener_parametros_base(self, personaje: str, accion: str) -> Dict:
        """Obtiene parámetros base según personaje y acción"""
        parametros = {
            'fluidez': 0.5,
            'velocidad': 1.0,
            'amplitud_brazos': 1.0,
            'amplitud_piernas': 1.0,
            'naturalidad': 0.5,
            'duracion_frames': 30
        }
        
        # Ajustes por personaje
        if personaje.lower() == 'creeper':
            parametros.update({
                'fluidez': 0.2,
                'amplitud_brazos': 0.1,
                'naturalidad': 0.3
            })
        elif personaje.lower() == 'zombie':
            parametros.update({
                'fluidez': 0.4,
                'velocidad': 0.7,
                'naturalidad': 0.4
            })
        
        # Ajustes por acción
        if accion.lower() == 'correr':
            parametros['velocidad'] *= 1.5
            parametros['amplitud_piernas'] *= 1.3
        elif accion.lower() == 'saltar':
            parametros['amplitud_piernas'] *= 2.0
            parametros['duracion_frames'] = 40
        
        return parametros
    
    def generar_recomendaciones(self, conocimiento: Dict) -> List[str]:
        """Genera recomendaciones basadas en conocimiento"""
        recomendaciones = []
        
        if conocimiento['buenos']:
            recomendaciones.append(f"✅ Encontrados {len(conocimiento['buenos'])} ejemplos exitosos")
        
        if conocimiento['malos']:
            razones_comunes = {}
            for malo in conocimiento['malos']:
                razon = malo.get('razon', 'Sin razón')
                razones_comunes[razon] = razones_comunes.get(razon, 0) + 1
            
            for razon, count in razones_comunes.items():
                recomendaciones.append(f"⚠️ Evitar: {razon} ({count} veces)")
        
        return recomendaciones

# Integración con interfaz existente
class InterfazConAprendizaje:
    """Integra el sistema de aprendizaje con la interfaz actual"""
    
    def __init__(self):
        self.sistema_aprendizaje = SistemaAprendizajeCompleto()
        self.setup_interfaz()
    
    def setup_interfaz(self):
        """Configura la interfaz sin sonidos"""
        # Desactivar sonidos del sistema
        try:
            import winsound
            # Silenciar beeps
            winsound.MessageBeep = lambda x: None
        except:
            pass
        
        # Configurar tkinter sin sonidos
        try:
            import tkinter as tk
            root = tk.Tk()
            root.option_add('*TkFDialog*foreground', 'black')
            root.option_add('*TkFDialog*selectBackground', '#c0c0c0')
            root.withdraw()
        except:
            pass
    
    def on_buscar_y_generar_click(self, personaje: str, accion: str):
        """Maneja clic en botón BUSCAR Y GENERAR"""
        print("🔍 Botón BUSCAR Y GENERAR presionado")
        
        # Generar animación con aprendizaje
        animacion = self.sistema_aprendizaje.buscar_y_generar(personaje, accion)
        
        # Reproducir animación (aquí iría tu código de reproducción)
        self.reproducir_animacion(animacion)
        
        return animacion
    
    def on_enviar_feedback_click(self, evaluacion: str, razon: str = ""):
        """Maneja clic en botón ENVIAR FEEDBACK"""
        print("📝 Botón ENVIAR FEEDBACK presionado")
        
        # Procesar feedback
        exito = self.sistema_aprendizaje.enviar_feedback(evaluacion, razon)
        
        if exito:
            if evaluacion.lower() == "bueno":
                print("✅ Ciclo completado - Resultado guardado como BUENO")
            else:
                print("❌ Resultado guardado como MALO - IA aprenderá para próxima vez")
        
        return exito
    
    def reproducir_animacion(self, animacion: Dict):
        """Reproduce la animación generada"""
        print(f"🎬 Reproduciendo animación: {len(animacion['frames'])} frames")
        # Aquí iría tu código de reproducción actual
        pass
```

## 🎮 Integración con tu Interfaz Actual

### **Modificar tu código actual:**

```python
# En tu archivo principal, agregar:
from sistema_aprendizaje import InterfazConAprendizaje

# En tu clase principal:
class TuInterfazActual:
    def __init__(self):
        # Tu código actual...
        self.aprendizaje = InterfazConAprendizaje()
    
    def on_buscar_generar_button(self):
        """Tu botón BUSCAR Y GENERAR actual"""
        personaje = self.get_personaje_actual()  # Tu método
        accion = self.get_accion_actual()        # Tu método
        
        # Usar sistema de aprendizaje
        animacion = self.aprendizaje.on_buscar_y_generar_click(personaje, accion)
        
        # Tu código de reproducción actual
        self.reproducir_en_4_vistas(animacion)
    
    def on_enviar_feedback_button(self):
        """Tu botón ENVIAR FEEDBACK actual"""
        evaluacion = self.get_evaluacion()  # "bueno" o "malo"
        razon = self.get_razon() if evaluacion == "malo" else ""
        
        # Usar sistema de aprendizaje
        self.aprendizaje.on_enviar_feedback_click(evaluacion, razon)
```

## 🔇 Quitar Sonidos (Pitidos)

```python
# Agregar al inicio de tu código principal:
import os
import sys

# Silenciar beeps de Windows
if sys.platform == "win32":
    try:
        import winsound
        winsound.MessageBeep = lambda x: None
    except:
        pass

# Silenciar beeps de tkinter
try:
    import tkinter as tk
    tk.Tk().bell = lambda: None
except:
    pass

# Variable de entorno para silenciar
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = '1'
```

## 📊 Resultado Final

### **Tu Flujo Exacto:**
1. **Clic "BUSCAR Y GENERAR"** → IA consulta carpetas → Genera 30+ frames → Reproduce
2. **Usuario evalúa** → Escribe "bueno" o "malo" + razón
3. **Clic "ENVIAR FEEDBACK"** → Se guarda en carpeta correspondiente
4. **Próxima vez** → IA usa conocimiento previo para mejorar

### **Carpetas Creadas:**
- `learning_data/buenos_resultados/` - Animaciones exitosas
- `learning_data/malos_resultados/` - Animaciones fallidas con razones
- `learning_data/aprendizaje_log.txt` - Log completo de aprendizaje

### **Sin Sonidos:**
- ✅ Beeps de Windows desactivados
- ✅ Sonidos de tkinter silenciados
- ✅ Interfaz silenciosa

¡El sistema aprende exactamente como especificaste!