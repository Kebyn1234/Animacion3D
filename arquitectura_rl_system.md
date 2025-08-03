# Arquitectura Técnica: Sistema de Aprendizaje por Refuerzo para Animaciones

## 🏗️ Estructura de Clases Principal

### 1. Agente de Aprendizaje por Refuerzo

```python
class RLAnimationAgent:
    """
    Agente principal que aprende a generar mejores animaciones
    usando Deep Q-Network (DQN) con Experience Replay
    """
    
    def __init__(self, state_dim=512, action_dim=64, lr=0.001):
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        
        # Redes neuronales
        self.q_network = DQN(state_dim, action_dim).to(self.device)
        self.target_network = DQN(state_dim, action_dim).to(self.device)
        self.optimizer = torch.optim.Adam(self.q_network.parameters(), lr=lr)
        
        # Memoria de experiencias
        self.memory = ExperienceReplay(capacity=50000)
        
        # Parámetros de aprendizaje
        self.epsilon = 0.9  # Exploración inicial alta
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.995
        self.gamma = 0.95  # Factor de descuento
        self.batch_size = 32
        
        # Métricas de rendimiento
        self.episode_rewards = []
        self.loss_history = []
        
    def get_state(self, command: str, context: dict) -> torch.Tensor:
        """Convierte comando y contexto en estado numérico"""
        
    def choose_action(self, state: torch.Tensor) -> torch.Tensor:
        """Selecciona acción usando ε-greedy"""
        
    def learn(self, batch_size: int = None):
        """Entrena la red neuronal con experiencias pasadas"""
        
    def update_target_network(self):
        """Actualiza la red objetivo para estabilidad"""
```

### 2. Red Neuronal DQN

```python
class DQN(nn.Module):
    """
    Deep Q-Network para estimar valores de acciones
    """
    
    def __init__(self, state_dim: int, action_dim: int):
        super(DQN, self).__init__()
        
        # Encoder para estados complejos
        self.state_encoder = nn.Sequential(
            nn.Linear(state_dim, 256),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(256, 128),
            nn.ReLU(),
            nn.Dropout(0.2)
        )
        
        # Estimador de valores Q
        self.q_head = nn.Sequential(
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, action_dim)
        )
        
        # Inicialización de pesos
        self.apply(self._init_weights)
    
    def forward(self, state: torch.Tensor) -> torch.Tensor:
        encoded = self.state_encoder(state)
        q_values = self.q_head(encoded)
        return q_values
    
    def _init_weights(self, module):
        if isinstance(module, nn.Linear):
            torch.nn.init.xavier_uniform_(module.weight)
            module.bias.data.fill_(0.01)
```

### 3. Generador de Animaciones Inteligente

```python
class IntelligentAnimationGenerator:
    """
    Generador que usa parámetros aprendidos por el agente RL
    para crear animaciones dinámicas y variadas
    """
    
    def __init__(self, skeleton_structure):
        self.skeleton = skeleton_structure
        self.parameter_network = AnimationParameterNetwork()
        self.sequence_generator = SequenceGeneratorLSTM()
        self.quality_evaluator = QualityEvaluator()
        
        # Base de conocimiento aprendido
        self.learned_patterns = {}
        self.successful_parameters = []
        
    def generate_animation(self, command: str, rl_parameters: torch.Tensor) -> List[Dict]:
        """
        Genera animación usando parámetros del agente RL
        """
        # 1. Interpretar comando
        animation_type = self.parse_command(command)
        
        # 2. Generar parámetros base usando RL
        base_params = self.parameter_network(rl_parameters)
        
        # 3. Crear secuencia temporal
        frames = self.sequence_generator.generate_sequence(
            animation_type, base_params, command
        )
        
        # 4. Aplicar variaciones inteligentes
        varied_frames = self.apply_intelligent_variations(frames, base_params)
        
        # 5. Evaluar y ajustar calidad
        quality_score = self.quality_evaluator.evaluate(varied_frames)
        if quality_score < 0.6:
            varied_frames = self.improve_animation(varied_frames, quality_score)
        
        return varied_frames
    
    def apply_intelligent_variations(self, frames: List[Dict], params: Dict) -> List[Dict]:
        """
        Aplica variaciones inteligentes basadas en aprendizaje previo
        """
        varied_frames = frames.copy()
        
        # Variación basada en éxito histórico
        for successful_param in self.successful_parameters[-10:]:  # Últimos 10 exitosos
            if self.is_compatible(params, successful_param):
                varied_frames = self.blend_parameters(varied_frames, successful_param)
        
        # Variación procedural inteligente
        for frame_idx, frame in enumerate(varied_frames):
            # Aplicar ruido adaptativo
            noise_level = self.calculate_adaptive_noise(frame_idx, len(frames))
            varied_frames[frame_idx] = self.add_intelligent_noise(frame, noise_level)
        
        return varied_frames
```

### 4. Red de Parámetros de Animación

```python
class AnimationParameterNetwork(nn.Module):
    """
    Red neuronal que convierte parámetros RL en parámetros de animación específicos
    """
    
    def __init__(self, rl_param_dim=64, output_dim=32):
        super().__init__()
        
        self.parameter_decoder = nn.Sequential(
            nn.Linear(rl_param_dim, 128),
            nn.ReLU(),
            nn.BatchNorm1d(128),
            nn.Linear(128, 64),
            nn.ReLU(),
            nn.Linear(64, output_dim),
            nn.Tanh()  # Normalizar salida entre -1 y 1
        )
        
    def forward(self, rl_params: torch.Tensor) -> Dict[str, float]:
        raw_params = self.parameter_decoder(rl_params)
        
        # Mapear a parámetros específicos de animación
        return {
            'leg_amplitude': raw_params[0] * 90,      # ±90 grados
            'arm_amplitude': raw_params[1] * 60,      # ±60 grados
            'body_bounce': raw_params[2] * 10,        # ±10 unidades
            'cycle_speed': raw_params[3] * 2 + 1,     # 0.5x a 2.5x velocidad
            'phase_offset': raw_params[4] * math.pi,  # Desfase de fase
            'asymmetry_factor': raw_params[5] * 0.3,  # Asimetría sutil
            'energy_level': raw_params[6] * 1.5 + 0.5, # Nivel de energía
            'smoothness': raw_params[7] * 0.5 + 0.5,   # Factor de suavizado
            # ... más parámetros según necesidad
        }
```

### 5. Generador de Secuencias LSTM

```python
class SequenceGeneratorLSTM(nn.Module):
    """
    LSTM que genera secuencias temporales coherentes de animación
    """
    
    def __init__(self, param_dim=32, hidden_dim=128, num_layers=2):
        super().__init__()
        
        self.hidden_dim = hidden_dim
        self.num_layers = num_layers
        
        # LSTM para generar secuencias
        self.lstm = nn.LSTM(
            input_size=param_dim,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=0.2
        )
        
        # Decoder para cada frame
        self.frame_decoder = nn.Sequential(
            nn.Linear(hidden_dim, 64),
            nn.ReLU(),
            nn.Linear(64, 32),  # Parámetros por frame
            nn.Tanh()
        )
        
    def generate_sequence(self, animation_type: str, base_params: Dict, 
                         command: str, num_frames: int = 30) -> List[Dict]:
        """
        Genera secuencia de frames usando LSTM
        """
        # Preparar entrada inicial
        initial_input = self.prepare_initial_input(base_params, animation_type)
        
        # Generar secuencia
        frames = []
        hidden = self.init_hidden(1)
        
        current_input = initial_input.unsqueeze(0)  # Batch dimension
        
        for frame_idx in range(num_frames):
            # Forward pass LSTM
            lstm_out, hidden = self.lstm(current_input, hidden)
            
            # Decodificar frame
            frame_params = self.frame_decoder(lstm_out.squeeze(0))
            
            # Convertir a formato de frame
            frame = self.params_to_frame(frame_params, frame_idx, num_frames)
            frames.append(frame)
            
            # Preparar entrada para siguiente frame
            current_input = self.prepare_next_input(frame_params, frame_idx)
        
        return frames
    
    def init_hidden(self, batch_size: int):
        """Inicializa estados ocultos del LSTM"""
        h0 = torch.zeros(self.num_layers, batch_size, self.hidden_dim)
        c0 = torch.zeros(self.num_layers, batch_size, self.hidden_dim)
        return (h0, c0)
```

### 6. Sistema de Recompensas Multi-Criterio

```python
class MultiCriteriaRewardSystem:
    """
    Sistema que calcula recompensas basadas en múltiples criterios
    """
    
    def __init__(self):
        self.criteria_weights = {
            'user_feedback': 0.4,      # Feedback directo del usuario
            'fluidity': 0.2,           # Fluidez de movimiento
            'realism': 0.2,            # Realismo biomecánico
            'novelty': 0.1,            # Novedad respecto al historial
            'consistency': 0.1         # Consistencia interna
        }
        
        self.feedback_history = deque(maxlen=1000)
        
    def calculate_reward(self, animation_frames: List[Dict], 
                        user_feedback: float = None,
                        animation_history: List = None) -> float:
        """
        Calcula recompensa total basada en múltiples criterios
        """
        rewards = {}
        
        # 1. Feedback del usuario (si disponible)
        if user_feedback is not None:
            rewards['user_feedback'] = self.normalize_user_feedback(user_feedback)
        else:
            rewards['user_feedback'] = 0.5  # Neutral si no hay feedback
        
        # 2. Fluidez de movimiento
        rewards['fluidity'] = self.calculate_fluidity_score(animation_frames)
        
        # 3. Realismo biomecánico
        rewards['realism'] = self.calculate_realism_score(animation_frames)
        
        # 4. Novedad
        if animation_history:
            rewards['novelty'] = self.calculate_novelty_score(
                animation_frames, animation_history
            )
        else:
            rewards['novelty'] = 0.5
        
        # 5. Consistencia interna
        rewards['consistency'] = self.calculate_consistency_score(animation_frames)
        
        # Calcular recompensa ponderada
        total_reward = sum(
            rewards[criterion] * weight 
            for criterion, weight in self.criteria_weights.items()
        )
        
        # Almacenar para análisis
        self.feedback_history.append({
            'total_reward': total_reward,
            'individual_rewards': rewards,
            'timestamp': time.time()
        })
        
        return total_reward
    
    def calculate_fluidity_score(self, frames: List[Dict]) -> float:
        """Calcula puntuación de fluidez basada en suavidad de transiciones"""
        if len(frames) < 2:
            return 0.5
        
        fluidity_scores = []
        
        for part in ['right_leg', 'left_leg', 'right_arm', 'left_arm', 'body']:
            angles = []
            for frame in frames:
                if part in frame and 'angle_x' in frame[part]:
                    angles.append(frame[part]['angle_x'])
            
            if len(angles) >= 2:
                # Calcular variaciones entre frames consecutivos
                variations = [abs(angles[i+1] - angles[i]) for i in range(len(angles)-1)]
                avg_variation = sum(variations) / len(variations)
                
                # Convertir a puntuación (menos variación = más fluido)
                fluidity = max(0, 1 - (avg_variation / 45))  # Normalizar por 45 grados
                fluidity_scores.append(fluidity)
        
        return sum(fluidity_scores) / len(fluidity_scores) if fluidity_scores else 0.5
```

### 7. Memoria de Experiencias Avanzada

```python
class AdvancedExperienceReplay:
    """
    Memoria de experiencias con priorización y análisis de patrones
    """
    
    def __init__(self, capacity: int = 50000):
        self.capacity = capacity
        self.memory = []
        self.priorities = []
        self.position = 0
        
        # Análisis de patrones
        self.pattern_analyzer = PatternAnalyzer()
        self.success_patterns = {}
        
    def store(self, state, action, reward, next_state, done, 
              animation_data=None, user_feedback=None):
        """
        Almacena experiencia con información adicional
        """
        experience = {
            'state': state,
            'action': action,
            'reward': reward,
            'next_state': next_state,
            'done': done,
            'animation_data': animation_data,
            'user_feedback': user_feedback,
            'timestamp': time.time()
        }
        
        # Calcular prioridad basada en recompensa y novedad
        priority = abs(reward) + 0.1  # Pequeño offset para evitar prioridad 0
        
        if len(self.memory) < self.capacity:
            self.memory.append(experience)
            self.priorities.append(priority)
        else:
            self.memory[self.position] = experience
            self.priorities[self.position] = priority
        
        self.position = (self.position + 1) % self.capacity
        
        # Analizar patrones si la experiencia fue exitosa
        if reward > 0.7 and animation_data:
            self.pattern_analyzer.analyze_success(experience)
    
    def sample_batch(self, batch_size: int = 32, use_prioritization: bool = True):
        """
        Muestrea batch con priorización opcional
        """
        if use_prioritization and len(self.priorities) > 0:
            # Muestreo basado en prioridades
            probabilities = np.array(self.priorities) / sum(self.priorities)
            indices = np.random.choice(
                len(self.memory), 
                size=min(batch_size, len(self.memory)),
                p=probabilities,
                replace=False
            )
        else:
            # Muestreo uniforme
            indices = np.random.choice(
                len(self.memory),
                size=min(batch_size, len(self.memory)),
                replace=False
            )
        
        batch = [self.memory[i] for i in indices]
        return batch, indices
    
    def get_success_patterns(self) -> Dict:
        """
        Retorna patrones identificados en experiencias exitosas
        """
        return self.pattern_analyzer.get_patterns()
```

## 🔄 Flujo de Entrenamiento

### Ciclo Principal de Aprendizaje

```mermaid
sequenceDiagram
    participant U as Usuario
    participant A as Agente RL
    participant G as Generador
    participant E as Evaluador
    participant M as Memoria
    
    U->>A: Comando "caminar rápido"
    A->>A: Procesar estado actual
    A->>A: Elegir acción (parámetros)
    A->>G: Generar animación
    G->>U: Mostrar animación
    U->>E: Dar feedback (1-5 estrellas)
    E->>E: Calcular recompensa total
    E->>M: Almacenar experiencia
    M->>A: Proporcionar batch para entrenamiento
    A->>A: Actualizar redes neuronales
    A->>A: Ajustar estrategia de exploración
```

### Proceso de Mejora Continua

1. **Inicialización**: Agente comienza con exploración alta (ε=0.9)
2. **Exploración**: Genera animaciones variadas para descubrir qué funciona
3. **Explotación**: Gradualmente usa más conocimiento aprendido
4. **Refinamiento**: Ajusta parámetros basándose en feedback acumulado
5. **Especialización**: Se adapta a preferencias específicas del usuario

## 📊 Métricas y Monitoreo

### Dashboard de Aprendizaje

```python
class LearningDashboard:
    """
    Dashboard para monitorear el progreso del aprendizaje
    """
    
    def __init__(self, agent: RLAnimationAgent):
        self.agent = agent
        self.metrics_history = {
            'episode_rewards': [],
            'loss_values': [],
            'exploration_rate': [],
            'user_satisfaction': [],
            'animation_quality': []
        }
    
    def update_metrics(self):
        """Actualiza todas las métricas"""
        
    def plot_learning_progress(self):
        """Genera gráficos de progreso"""
        
    def generate_report(self) -> Dict:
        """Genera reporte completo de rendimiento"""
```

Esta arquitectura proporciona un sistema verdaderamente inteligente que:

1. **Aprende** de cada interacción del usuario
2. **Se adapta** a preferencias individuales  
3. **Mejora** continuamente su calidad
4. **Innova** con combinaciones creativas
5. **Recuerda** patrones exitosos
6. **Evoluciona** su estrategia de generación

El resultado será un sistema que realmente "piensa" sobre las animaciones en lugar de simplemente aplicar fórmulas fijas.