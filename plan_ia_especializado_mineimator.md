# Sistema de IA Especializado para Mine-imator: Pulidor Inteligente de Animaciones

## 🎯 Contexto Real del Sistema

### Tu Flujo de Trabajo Actual:
1. **Modelado**: Creas personajes diversos (Steve, Creeper, Vaca, Pollo, mods, etc.)
2. **Estructuración**: Defines pivotes y bends para cada personaje único
3. **Animación**: Usas tu programa para pulir movimientos frame por frame
4. **Extracción**: Obtienes coordenadas precisas (posición, rotación) por frame
5. **Exportación**: Transfiere datos pulidos a Mine-imator

### Problema Identificado:
Tu sistema actual genera las mismas animaciones mecánicas para cualquier personaje, sin considerar:
- Anatomía específica del personaje (Creeper vs Vaca vs Pollo)
- Características de movimiento únicas
- Fluidez natural según la criatura
- Variaciones creativas

## 🧠 Solución IA Especializada: "Pulidor Inteligente Universal"

### Concepto Central:
Un sistema de IA que aprende las características de movimiento de cada tipo de personaje y genera animaciones fluidas y naturales específicas para cada anatomía.

## 🏗️ Arquitectura Especializada

### 1. Analizador de Estructuras de Personajes

```python
class CharacterStructureAnalyzer:
    """
    Analiza automáticamente la estructura de cualquier personaje
    y determina sus características de movimiento
    """
    
    def __init__(self):
        self.character_profiles = {}
        self.movement_patterns = {
            'humanoid': ['steve', 'alex', 'zombie', 'skeleton'],
            'quadruped': ['cow', 'pig', 'sheep', 'horse'],
            'bird': ['chicken', 'parrot'],
            'unique': ['creeper', 'enderman', 'spider'],
            'custom_mod': []  # Para personajes de mods
        }
    
    def analyze_character_structure(self, structure_file: str) -> Dict:
        """
        Analiza estructura de personaje y determina:
        - Tipo de anatomía (bípedo, cuadrúpedo, etc.)
        - Puntos de articulación principales
        - Limitaciones de movimiento
        - Características especiales
        """
        with open(structure_file, 'r') as f:
            structure = json.load(f)
        
        analysis = {
            'character_name': structure.get('name', 'unknown'),
            'anatomy_type': self.detect_anatomy_type(structure),
            'pivot_points': self.extract_pivot_points(structure),
            'bend_joints': self.extract_bend_joints(structure),
            'movement_constraints': self.calculate_movement_constraints(structure),
            'special_features': self.detect_special_features(structure)
        }
        
        return analysis
    
    def detect_anatomy_type(self, structure: Dict) -> str:
        """Detecta tipo de anatomía basado en la estructura"""
        parts = [part['name'].lower() for part in structure.get('parts', [])]
        
        # Detectar patrones anatómicos
        if any('leg' in part for part in parts) and len([p for p in parts if 'leg' in p]) == 2:
            return 'humanoid'  # 2 piernas = humanoide
        elif len([p for p in parts if 'leg' in p]) == 4:
            return 'quadruped'  # 4 piernas = cuadrúpedo
        elif 'wing' in ' '.join(parts):
            return 'bird'  # Tiene alas = ave
        elif 'tentacle' in ' '.join(parts):
            return 'tentacled'  # Tentáculos = criatura especial
        else:
            return 'unique'  # Anatomía única
    
    def calculate_movement_constraints(self, structure: Dict) -> Dict:
        """
        Calcula limitaciones de movimiento basadas en anatomía
        """
        constraints = {}
        
        for part in structure.get('parts', []):
            part_name = part['name']
            part_type = part.get('type', 'pivot')
            
            # Definir rangos de movimiento realistas
            if 'leg' in part_name.lower():
                if part_type == 'pivot':  # Cadera
                    constraints[part_name] = {'x': (-60, 60), 'y': (-30, 30), 'z': (-45, 45)}
                else:  # Rodilla/bend
                    constraints[part_name] = {'x': (0, 120), 'y': (-10, 10), 'z': (-5, 5)}
            
            elif 'arm' in part_name.lower():
                if part_type == 'pivot':  # Hombro
                    constraints[part_name] = {'x': (-90, 90), 'y': (-45, 45), 'z': (-90, 90)}
                else:  # Codo/bend
                    constraints[part_name] = {'x': (0, 150), 'y': (-10, 10), 'z': (-5, 5)}
            
            elif 'wing' in part_name.lower():
                constraints[part_name] = {'x': (-45, 45), 'y': (-90, 90), 'z': (-30, 30)}
            
            elif 'tail' in part_name.lower():
                constraints[part_name] = {'x': (-30, 30), 'y': (-45, 45), 'z': (-60, 60)}
        
        return constraints
```

### 2. Generador de Animaciones Específico por Personaje

```python
class CharacterSpecificAnimationGenerator:
    """
    Genera animaciones adaptadas a cada tipo de personaje
    """
    
    def __init__(self, character_analyzer):
        self.analyzer = character_analyzer
        self.movement_libraries = {
            'humanoid': HumanoidMovementLibrary(),
            'quadruped': QuadrupedMovementLibrary(),
            'bird': BirdMovementLibrary(),
            'unique': UniqueMovementLibrary()
        }
        
        # IA especializada por tipo
        self.specialized_agents = {
            'humanoid': RLAgent(state_dim=256, action_dim=32),
            'quadruped': RLAgent(state_dim=320, action_dim=48),  # Más articulaciones
            'bird': RLAgent(state_dim=200, action_dim=24),
            'unique': RLAgent(state_dim=400, action_dim=64)  # Máxima flexibilidad
        }
    
    def generate_character_animation(self, character_structure: Dict, 
                                   animation_command: str) -> Dict:
        """
        Genera animación específica para el personaje
        """
        # 1. Analizar estructura del personaje
        analysis = self.analyzer.analyze_character_structure(character_structure)
        
        # 2. Seleccionar IA especializada
        anatomy_type = analysis['anatomy_type']
        specialized_agent = self.specialized_agents[anatomy_type]
        movement_lib = self.movement_libraries[anatomy_type]
        
        # 3. Generar animación base adaptada
        base_animation = movement_lib.generate_base_animation(
            animation_command, 
            analysis['movement_constraints']
        )
        
        # 4. IA mejora la animación
        enhanced_animation = specialized_agent.enhance_animation(
            base_animation, 
            analysis,
            animation_command
        )
        
        # 5. Aplicar características especiales del personaje
        final_animation = self.apply_character_specifics(
            enhanced_animation, 
            analysis
        )
        
        return {
            'character_name': analysis['character_name'],
            'anatomy_type': anatomy_type,
            'animation_command': animation_command,
            'frames': final_animation,
            'export_data': self.prepare_mineimator_export(final_animation, analysis),
            'metadata': {
                'total_frames': len(final_animation),
                'pivot_count': len(analysis['pivot_points']),
                'bend_count': len(analysis['bend_joints']),
                'generated_by': f'IA_Specialized_{anatomy_type}'
            }
        }
    
    def apply_character_specifics(self, animation: List[Dict], 
                                analysis: Dict) -> List[Dict]:
        """
        Aplica características específicas del personaje
        """
        character_name = analysis['character_name'].lower()
        
        # Aplicar modificadores específicos
        if 'creeper' in character_name:
            # Creepers se mueven rígidamente
            animation = self.apply_rigid_movement(animation, stiffness=0.8)
            
        elif 'chicken' in character_name:
            # Pollos tienen movimiento nervioso y picoteo
            animation = self.apply_nervous_movement(animation)
            animation = self.add_pecking_motion(animation)
            
        elif 'cow' in character_name:
            # Vacas se mueven lentamente y pesadamente
            animation = self.apply_heavy_movement(animation, weight_factor=1.5)
            
        elif 'enderman' in character_name:
            # Endermen tienen movimientos erráticos y teletransporte
            animation = self.apply_erratic_movement(animation)
            
        elif 'spider' in character_name:
            # Arañas tienen movimiento de múltiples patas coordinado
            animation = self.apply_multi_leg_coordination(animation)
        
        return animation
    
    def prepare_mineimator_export(self, animation: List[Dict], 
                                analysis: Dict) -> Dict:
        """
        Prepara datos específicamente para exportar a Mine-imator
        """
        export_data = {
            'character_name': analysis['character_name'],
            'total_frames': len(animation),
            'fps': 30,  # Mine-imator estándar
            'keyframes': []
        }
        
        for frame_idx, frame in enumerate(animation):
            keyframe = {
                'frame_number': frame_idx,
                'timestamp': frame_idx / 30.0,  # Tiempo en segundos
                'transformations': {}
            }
            
            # Extraer transformaciones para cada parte
            for part_name, part_data in frame.items():
                if isinstance(part_data, dict) and 'coords' in part_data:
                    keyframe['transformations'][part_name] = {
                        'position': {
                            'x': part_data['coords'][0],
                            'y': part_data['coords'][1], 
                            'z': part_data['coords'][2]
                        },
                        'rotation': {
                            'x': part_data.get('angle_x', 0),
                            'y': part_data.get('angle_y', 0),
                            'z': part_data.get('angle_z', 0)
                        },
                        'scale': part_data.get('scale', [1, 1, 1])
                    }
            
            export_data['keyframes'].append(keyframe)
        
        return export_data
```

### 3. Bibliotecas de Movimiento Especializadas

```python
class QuadrupedMovementLibrary:
    """
    Biblioteca especializada para animales cuadrúpedos
    """
    
    def generate_walk_cycle(self, constraints: Dict) -> List[Dict]:
        """Genera ciclo de caminar para cuadrúpedos"""
        frames = []
        
        for frame in range(30):
            phase = (frame / 30) * 2 * math.pi
            
            frame_data = {}
            
            # Patrón de caminar cuadrúpedo: diagonal opuesta
            # Pata delantera derecha + trasera izquierda juntas
            front_right_phase = phase
            back_left_phase = phase
            front_left_phase = phase + math.pi
            back_right_phase = phase + math.pi
            
            # Aplicar movimiento con limitaciones anatómicas
            frame_data['front_right_leg'] = {
                'angle_x': np.clip(math.sin(front_right_phase) * 30, 
                                 constraints['front_right_leg']['x'][0],
                                 constraints['front_right_leg']['x'][1]),
                'angle_y': 0,
                'angle_z': 0
            }
            
            # Movimiento del cuerpo más sutil para cuadrúpedos
            frame_data['body'] = {
                'angle_x': math.sin(phase * 2) * 2,  # Menos bounce que bípedos
                'angle_y': 0,
                'angle_z': math.sin(phase) * 1  # Balanceo lateral sutil
            }
            
            frames.append(frame_data)
        
        return frames
    
    def generate_gallop_cycle(self, constraints: Dict) -> List[Dict]:
        """Genera galope para cuadrúpedos"""
        frames = []
        
        for frame in range(20):  # Galope más rápido
            phase = (frame / 20) * 2 * math.pi
            
            frame_data = {}
            
            # Patrón de galope: todas las patas delanteras, luego traseras
            if frame < 5:  # Fase de impulso trasero
                frame_data['back_right_leg'] = {'angle_x': -45, 'angle_y': 0, 'angle_z': 0}
                frame_data['back_left_leg'] = {'angle_x': -45, 'angle_y': 0, 'angle_z': 0}
                frame_data['front_right_leg'] = {'angle_x': 30, 'angle_y': 0, 'angle_z': 0}
                frame_data['front_left_leg'] = {'angle_x': 30, 'angle_y': 0, 'angle_z': 0}
                
            elif frame < 10:  # Fase aérea
                frame_data['body'] = {'angle_x': -10, 'angle_y': 0, 'angle_z': 0}
                # Todas las patas recogidas
                
            else:  # Fase de aterrizaje delantero
                frame_data['front_right_leg'] = {'angle_x': -30, 'angle_y': 0, 'angle_z': 0}
                frame_data['front_left_leg'] = {'angle_x': -30, 'angle_y': 0, 'angle_z': 0}
            
            frames.append(frame_data)
        
        return frames

class BirdMovementLibrary:
    """
    Biblioteca especializada para aves
    """
    
    def generate_flight_cycle(self, constraints: Dict) -> List[Dict]:
        """Genera ciclo de vuelo para aves"""
        frames = []
        
        for frame in range(24):  # Ciclo de aleteo
            phase = (frame / 24) * 2 * math.pi
            
            frame_data = {}
            
            # Aleteo de alas
            wing_angle = math.sin(phase) * 60  # Aleteo amplio
            
            frame_data['right_wing'] = {
                'angle_x': wing_angle,
                'angle_y': math.cos(phase) * 15,  # Rotación para propulsión
                'angle_z': math.sin(phase * 2) * 10  # Ajuste fino
            }
            
            frame_data['left_wing'] = {
                'angle_x': wing_angle,
                'angle_y': -math.cos(phase) * 15,  # Opuesto para simetría
                'angle_z': -math.sin(phase * 2) * 10
            }
            
            # Movimiento del cuerpo en vuelo
            frame_data['body'] = {
                'angle_x': math.sin(phase * 0.5) * 5,  # Cabeceo suave
                'angle_y': 0,
                'angle_z': math.sin(phase * 0.3) * 3  # Balanceo lateral
            }
            
            # Patas recogidas durante vuelo
            frame_data['right_leg'] = {'angle_x': 45, 'angle_y': 0, 'angle_z': 0}
            frame_data['left_leg'] = {'angle_x': 45, 'angle_y': 0, 'angle_z': 0}
            
            frames.append(frame_data)
        
        return frames
    
    def generate_pecking_animation(self, constraints: Dict) -> List[Dict]:
        """Genera animación de picoteo"""
        frames = []
        
        for frame in range(15):  # Picoteo rápido
            progress = frame / 15
            
            frame_data = {}
            
            if progress < 0.3:  # Preparación
                head_angle = progress * 60  # Cabeza hacia abajo
            elif progress < 0.6:  # Picoteo
                head_angle = 60 - (progress - 0.3) * 100  # Movimiento rápido
            else:  # Retorno
                head_angle = -30 + (progress - 0.6) * 75  # Volver a posición
            
            frame_data['head'] = {
                'angle_x': head_angle,
                'angle_y': 0,
                'angle_z': 0
            }
            
            # Cuerpo se inclina ligeramente
            frame_data['body'] = {
                'angle_x': head_angle * 0.2,
                'angle_y': 0,
                'angle_z': 0
            }
            
            frames.append(frame_data)
        
        return frames
```

### 4. Sistema de Aprendizaje Específico por Personaje

```python
class CharacterSpecificLearningSystem:
    """
    Sistema que aprende patrones específicos para cada tipo de personaje
    """
    
    def __init__(self):
        self.character_knowledge = {}
        self.successful_patterns = {}
        
    def learn_character_preferences(self, character_name: str, 
                                  animation_command: str,
                                  user_feedback: Dict,
                                  animation_data: Dict):
        """
        Aprende preferencias específicas para cada personaje
        """
        if character_name not in self.character_knowledge:
            self.character_knowledge[character_name] = {
                'anatomy_type': animation_data['anatomy_type'],
                'preferred_parameters': {},
                'successful_animations': [],
                'user_preferences': {
                    'fluidity_preference': 0.5,
                    'realism_preference': 0.5,
                    'creativity_preference': 0.5
                }
            }
        
        char_data = self.character_knowledge[character_name]
        
        # Actualizar preferencias basadas en feedback
        if user_feedback['rating'] >= 4:  # Feedback positivo
            # Guardar parámetros exitosos
            char_data['successful_animations'].append({
                'command': animation_command,
                'parameters': animation_data.get('parameters', {}),
                'rating': user_feedback['rating'],
                'aspects': user_feedback.get('aspects', {})
            })
            
            # Actualizar preferencias del usuario para este personaje
            aspects = user_feedback.get('aspects', {})
            if 'fluidity' in aspects:
                char_data['user_preferences']['fluidity_preference'] = \
                    (char_data['user_preferences']['fluidity_preference'] + aspects['fluidity']/5) / 2
    
    def get_character_recommendations(self, character_name: str, 
                                    animation_command: str) -> Dict:
        """
        Obtiene recomendaciones específicas para el personaje
        """
        if character_name not in self.character_knowledge:
            return {'recommendations': [], 'confidence': 0.0}
        
        char_data = self.character_knowledge[character_name]
        recommendations = []
        
        # Buscar animaciones similares exitosas
        for anim in char_data['successful_animations']:
            if self.is_similar_command(anim['command'], animation_command):
                recommendations.append({
                    'parameter_set': anim['parameters'],
                    'confidence': anim['rating'] / 5.0,
                    'reason': f"Funcionó bien para '{anim['command']}'"
                })
        
        return {
            'recommendations': recommendations,
            'user_preferences': char_data['user_preferences'],
            'character_specific_tips': self.get_character_tips(character_name)
        }
    
    def get_character_tips(self, character_name: str) -> List[str]:
        """Obtiene consejos específicos para animar el personaje"""
        tips = []
        
        if 'creeper' in character_name.lower():
            tips = [
                "Los Creepers se mueven rígidamente - evita movimientos fluidos",
                "Mantén los brazos pegados al cuerpo",
                "Movimiento de caminar debe ser mecánico y entrecortado"
            ]
        elif 'chicken' in character_name.lower():
            tips = [
                "Los pollos tienen movimientos nerviosos y rápidos",
                "Agrega pequeños movimientos de cabeza constantemente",
                "Las alas pueden aletear sutilmente incluso caminando"
            ]
        elif 'cow' in character_name.lower():
            tips = [
                "Las vacas se mueven lenta y pesadamente",
                "Movimientos amplios pero lentos",
                "La cola puede balancearse para espantar moscas"
            ]
        
        return tips
```

### 5. Exportador Especializado para Mine-imator

```python
class MineimatorExporter:
    """
    Exportador especializado que genera archivos perfectos para Mine-imator
    """
    
    def __init__(self):
        self.export_formats = {
            'mineimator_project': self.export_mineimator_project,
            'keyframe_data': self.export_keyframe_data,
            'csv_timeline': self.export_csv_timeline
        }
    
    def export_animation_for_mineimator(self, animation_data: Dict, 
                                      export_format: str = 'mineimator_project') -> str:
        """
        Exporta animación en formato específico para Mine-imator
        """
        exporter = self.export_formats.get(export_format, self.export_keyframe_data)
        return exporter(animation_data)
    
    def export_mineimator_project(self, animation_data: Dict) -> str:
        """
        Genera archivo de proyecto completo para Mine-imator
        """
        project_data = {
            'project_name': f"{animation_data['character_name']}_{animation_data['animation_command']}",
            'version': '2.0.0',
            'fps': 30,
            'total_frames': animation_data['metadata']['total_frames'],
            'character': {
                'name': animation_data['character_name'],
                'type': animation_data['anatomy_type'],
                'parts': []
            },
            'timeline': {
                'keyframes': animation_data['export_data']['keyframes']
            }
        }
        
        # Generar archivo .miproject
        filename = f"{project_data['project_name']}.miproject"
        
        with open(filename, 'w') as f:
            json.dump(project_data, f, indent=2)
        
        return filename
    
    def export_keyframe_data(self, animation_data: Dict) -> str:
        """
        Exporta solo los datos de keyframes para importar manualmente
        """
        keyframes = animation_data['export_data']['keyframes']
        
        # Formato optimizado para Mine-imator
        mineimator_keyframes = []
        
        for keyframe in keyframes:
            mi_keyframe = {
                'frame': keyframe['frame_number'],
                'time': keyframe['timestamp'],
                'parts': {}
            }
            
            for part_name, transform in keyframe['transformations'].items():
                mi_keyframe['parts'][part_name] = {
                    'pos': [transform['position']['x'], 
                           transform['position']['y'], 
                           transform['position']['z']],
                    'rot': [transform['rotation']['x'], 
                           transform['rotation']['y'], 
                           transform['rotation']['z']],
                    'scale': transform.get('scale', [1, 1, 1])
                }
            
            mineimator_keyframes.append(mi_keyframe)
        
        filename = f"{animation_data['character_name']}_keyframes.json"
        
        with open(filename, 'w') as f:
            json.dump(mineimator_keyframes, f, indent=2)
        
        return filename
```

## 🎮 Interfaz Especializada para tu Flujo de Trabajo

### Panel de Gestión de Personajes

```python
class CharacterManagementPanel:
    """
    Panel especializado para gestionar diferentes personajes
    """
    
    def __init__(self, parent):
        self.setup_character_panel(parent)
        self.current_character = None
        self.character_library = {}
        
    def setup_character_panel(self, parent):
        # Panel de selección de personaje
        char_frame = tk.LabelFrame(parent, text="🎭 Gestión de Personajes", 
                                  font=('Arial', 12, 'bold'))
        char_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Lista de personajes disponibles
        self.character_listbox = tk.Listbox(char_frame, height=6)
        self.character_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)
        
        # Botones de gestión
        button_frame = tk.Frame(char_frame)
        button_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=5)
        
        tk.Button(button_frame, text="📁 Cargar Estructura", 
                 command=self.load_character_structure).pack(fill=tk.X, pady=2)
        
        tk.Button(button_frame, text="🔍 Analizar Personaje", 
                 command=self.analyze_current_character).pack(fill=tk.X, pady=2)
        
        tk.Button(button_frame, text="💾 Guardar Perfil", 
                 command=self.save_character_profile).pack(fill=tk.X, pady=2)
        
        # Panel de información del personaje
        self.setup_character_info_panel(parent)
    
    def load_character_structure(self):
        """Carga estructura de personaje desde archivo"""
        from tkinter import filedialog
        
        filename = filedialog.askopenfilename(
            title="Seleccionar estructura de personaje",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    structure = json.load(f)
                
                # Analizar estructura
                analyzer = CharacterStructureAnalyzer()
                analysis = analyzer.analyze_character_structure(structure)
                
                # Agregar a biblioteca
                char_name = analysis['character_name']
                self.character_library[char_name] = {
                    'structure': structure,
                    'analysis': analysis,
                    'file_path': filename
                }
                
                # Actualizar lista
                self.character_listbox.insert(tk.END, char_name)
                
                # Seleccionar automáticamente
                self.character_listbox.selection_set(tk.END)
                self.on_character_selected()
                
                messagebox.showinfo("Éxito", f"Personaje '{char_name}' cargado correctamente")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error cargando personaje: {e}")
    
    def on_character_selected(self):
        """Maneja selección de personaje"""
        selection = self.character_listbox.curselection()
        if selection:
            char_name = self.character_listbox.get(selection[0])
            self.current_character = self.character_library[char_name]
            self.update_character_info_display()
    
    def update_character_info_display(self):
        """Actualiza display de información del personaje"""
        if not self.current_character:
            return
        
        analysis = self.current_character['analysis']
        
        # Actualizar labels de información
        self.char_name_label.config(text=f"Personaje: {analysis['character_name']}")
        self.anatomy_label.config(text=f"Anatomía: {analysis['anatomy_type']}")
        self.pivots_label.config(text=f"Pivotes: {len(analysis['pivot_points'])}")
        self.bends_label.config(text=f"Articulaciones: {len(analysis['bend_joints'])}")
        
        # Mostrar características especiales
        features = analysis.get('special_features', [])
        features_text = ", ".join(features) if features else "Ninguna"
        self.features_label.config(text=f"Características: {features_text}")
```

## 🚀 Beneficios Específicos para tu Flujo de Trabajo

### 1. Inteligencia Específica por Personaje
- **Creeper**: Movimientos rígidos y mecánicos
- **Vaca**: Movimientos lentos y pesados con balanceo de cola
- **Pollo**: Movimientos nerviosos con picoteo
- **Personajes de Mods**: Análisis automático de anatomía única

### 2. Exportación Perfecta para Mine-imator
- Coordenadas exactas frame por frame
- Formato compatible con Mine-imator 2.0
- Preservación de jerarquías de pivotes y bends
- Exportación de proyectos completos

### 3. Aprendizaje Continuo
- Recuerda qué funciona bien para cada personaje
- Se adapta a tu estilo de animación preferido
- Mejora automáticamente la fluidez específica por criatura

### 4. Flujo de Trabajo Optimizado
```
1. Cargas estructura del personaje → Sistema analiza anatomía automáticamente
2. Solicitas animación → IA genera movimiento específico para esa criatura  
3. Evalúas resultado → Sistema aprende tus preferencias
4. Exportas a Mine-imator → Datos perfectamente formateados
```

Este sistema transformará tu herramienta de "pulidor de animaciones" en un verdadero asistente inteligente que entiende las diferencias entre animar un Creeper rígido vs un pollo nervioso vs una vaca pesada, y genera movimientos natur