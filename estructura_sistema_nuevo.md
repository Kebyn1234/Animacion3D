# Estructura del Nuevo Sistema de IA

## 📁 Estructura de Directorios Completa

```
minecraft_ai_system/
├── 📁 core/                           # Núcleo del sistema
│   ├── __init__.py
│   ├── main_ai_system.py              # Sistema principal mejorado
│   ├── config_manager.py              # Gestor de configuración
│   └── logger.py                      # Sistema de logging avanzado
│
├── 📁 rl_agent/                       # Agente de Aprendizaje por Refuerzo
│   ├── __init__.py
│   ├── dqn_agent.py                   # Agente DQN principal
│   ├── neural_networks.py             # Redes neuronales (DQN, Target)
│   ├── experience_replay.py           # Memoria de experiencias
│   ├── exploration_strategy.py        # Estrategias de exploración
│   ├── rl_config.py                   # Configuración específica de RL
│   └── training_loop.py               # Loop de entrenamiento
│
├── 📁 ai_generator/                   # Generador Inteligente de Animaciones
│   ├── __init__.py
│   ├── intelligent_generator.py       # Generador principal
│   ├── parameter_network.py           # Red de parámetros
│   ├── sequence_lstm.py               # LSTM para secuencias
│   ├── variation_engine.py            # Motor de variaciones
│   ├── pattern_analyzer.py            # Analizador de patrones
│   └── animation_blender.py           # Mezclador de animaciones
│
├── 📁 evaluation/                     # Sistema de Evaluación
│   ├── __init__.py
│   ├── quality_evaluator.py           # Evaluador principal
│   ├── fluidity_analyzer.py           # Análisis de fluidez
│   ├── realism_checker.py             # Verificador de realismo
│   ├── novelty_detector.py            # Detector de novedad
│   ├── consistency_validator.py       # Validador de consistencia
│   └── reward_calculator.py           # Calculador de recompensas
│
├── 📁 ui/                            # Interfaz de Usuario
│   ├── __init__.py
│   ├── main_window.py                 # Ventana principal
│   ├── training_interface.py          # Interfaz de entrenamiento
│   ├── feedback_panel.py              # Panel de feedback
│   ├── metrics_dashboard.py           # Dashboard de métricas
│   ├── config_panel.py                # Panel de configuración
│   ├── animation_viewer.py            # Visor de animaciones
│   └── progress_tracker.py            # Seguimiento de progreso
│
├── 📁 data_collection/               # Recolección de Datos
│   ├── __init__.py
│   ├── web_scraper.py                 # Scraper de referencias
│   ├── reference_database.py          # Base de datos de referencias
│   ├── motion_analyzer.py             # Analizador de movimientos
│   ├── data_preprocessor.py           # Preprocesador de datos
│   └── synthetic_data_generator.py    # Generador de datos sintéticos
│
├── 📁 legacy/                        # Sistema Anterior (Compatibilidad)
│   ├── __init__.py
│   ├── animation_generator.py         # Generador original (modificado)
│   ├── skeleton_visualizer.py         # Visualizador original
│   ├── data_structures.py             # Estructuras de datos originales
│   └── compatibility_wrapper.py       # Wrapper de compatibilidad
│
├── 📁 models/                        # Modelos Entrenados
│   ├── checkpoints/                   # Checkpoints de entrenamiento
│   ├── pretrained/                    # Modelos preentrenados
│   ├── user_profiles/                 # Perfiles de usuario
│   └── backup/                        # Respaldos de modelos
│
├── 📁 data/                          # Datos del Sistema
│   ├── training_data/                 # Datos de entrenamiento
│   ├── reference_animations/          # Animaciones de referencia
│   ├── user_feedback/                 # Feedback de usuarios
│   ├── metrics_history/               # Historial de métricas
│   └── exported_animations/           # Animaciones exportadas
│
├── 📁 utils/                         # Utilidades
│   ├── __init__.py
│   ├── math_utils.py                  # Utilidades matemáticas
│   ├── animation_utils.py             # Utilidades de animación
│   ├── file_utils.py                  # Utilidades de archivos
│   ├── visualization_utils.py         # Utilidades de visualización
│   └── performance_utils.py           # Utilidades de rendimiento
│
├── 📁 tests/                         # Pruebas
│   ├── __init__.py
│   ├── test_rl_agent.py              # Pruebas del agente RL
│   ├── test_generator.py             # Pruebas del generador
│   ├── test_evaluation.py            # Pruebas de evaluación
│   ├── test_ui.py                    # Pruebas de interfaz
│   └── test_integration.py           # Pruebas de integración
│
├── 📁 docs/                          # Documentación
│   ├── api_reference.md              # Referencia de API
│   ├── user_guide.md                 # Guía de usuario
│   ├── developer_guide.md            # Guía de desarrollador
│   ├── architecture.md               # Documentación de arquitectura
│   └── changelog.md                  # Registro de cambios
│
├── 📁 scripts/                       # Scripts de Utilidad
│   ├── install_dependencies.py       # Instalador de dependencias
│   ├── migrate_from_legacy.py        # Migrador desde sistema anterior
│   ├── train_model.py                # Script de entrenamiento
│   ├── export_model.py               # Exportador de modelos
│   └── benchmark.py                  # Script de benchmarking
│
├── 📁 config/                        # Configuraciones
│   ├── default_config.yaml           # Configuración por defecto
│   ├── rl_hyperparameters.yaml       # Hiperparámetros de RL
│   ├── ui_settings.yaml              # Configuración de UI
│   └── logging_config.yaml           # Configuración de logging
│
├── requirements.txt                   # Dependencias principales
├── requirements_dev.txt              # Dependencias de desarrollo
├── setup.py                          # Script de instalación
├── README.md                         # Documentación principal
├── LICENSE                           # Licencia
└── .gitignore                        # Archivos ignorados por Git
```

## 🔧 Archivos Principales Detallados

### 1. Core System (`core/main_ai_system.py`)

```python
#!/usr/bin/env python3
"""
Sistema Principal de IA para Animaciones de Minecraft
Versión 3.0 - Con Aprendizaje por Refuerzo Real
"""

import sys
import os
import logging
from pathlib import Path
from typing import Dict, List, Optional, Any

# Imports del nuevo sistema
from rl_agent.dqn_agent import RLAnimationAgent
from ai_generator.intelligent_generator import IntelligentAnimationGenerator
from evaluation.quality_evaluator import QualityEvaluator
from ui.training_interface import TrainingInterface
from data_collection.web_scraper import ReferenceDataCollector
from legacy.compatibility_wrapper import LegacyCompatibilityWrapper

class MinecraftAISystem:
    """
    Sistema principal mejorado con IA real
    """
    
    def __init__(self, config_path: Optional[str] = None):
        self.version = "3.0.0"
        self.title = "🧠 MINECRAFT AI ANIMATOR - CON IA REAL"
        
        # Configuración
        self.config = self.load_config(config_path)
        
        # Componentes principales
        self.rl_agent = None
        self.generator = None
        self.evaluator = None
        self.ui = None
        self.data_collector = None
        self.legacy_wrapper = None
        
        # Estado del sistema
        self.is_initialized = False
        self.training_mode = False
        self.current_session = None
        
        # Métricas
        self.session_metrics = {
            'animations_generated': 0,
            'user_feedback_count': 0,
            'average_satisfaction': 0.0,
            'learning_progress': 0.0
        }
        
    def initialize(self) -> bool:
        """Inicializa todos los componentes del sistema"""
        try:
            logging.info("🚀 Inicializando Minecraft AI System v3.0...")
            
            # 1. Inicializar agente RL
            self.rl_agent = RLAnimationAgent(
                state_dim=self.config['rl']['state_dimension'],
                action_dim=self.config['rl']['action_dimension'],
                learning_rate=self.config['rl']['learning_rate']
            )
            
            # 2. Inicializar generador inteligente
            self.generator = IntelligentAnimationGenerator(
                rl_agent=self.rl_agent,
                config=self.config['generator']
            )
            
            # 3. Inicializar evaluador
            self.evaluator = QualityEvaluator(
                config=self.config['evaluation']
            )
            
            # 4. Inicializar recolector de datos
            self.data_collector = ReferenceDataCollector(
                config=self.config['data_collection']
            )
            
            # 5. Inicializar wrapper de compatibilidad
            self.legacy_wrapper = LegacyCompatibilityWrapper()
            
            # 6. Cargar modelos preentrenados si existen
            self.load_pretrained_models()
            
            self.is_initialized = True
            logging.info("✅ Sistema inicializado correctamente")
            return True
            
        except Exception as e:
            logging.error(f"❌ Error inicializando sistema: {e}")
            return False
    
    def start_training_mode(self):
        """Inicia el modo de entrenamiento interactivo"""
        if not self.is_initialized:
            raise RuntimeError("Sistema no inicializado")
        
        # Inicializar interfaz de entrenamiento
        self.ui = TrainingInterface(
            ai_system=self,
            config=self.config['ui']
        )
        
        self.training_mode = True
        self.ui.show()
    
    def generate_animation(self, command: str, user_context: Dict = None) -> Dict[str, Any]:
        """
        Genera animación usando IA
        
        Args:
            command: Comando de animación ("caminar rápido")
            user_context: Contexto del usuario y preferencias
            
        Returns:
            Diccionario con animación generada y metadatos
        """
        if not self.is_initialized:
            # Fallback al sistema anterior
            return self.legacy_wrapper.generate_animation(command)
        
        try:
            # Generar usando IA
            result = self.generator.generate_animation(command, user_context)
            
            # Actualizar métricas
            self.session_metrics['animations_generated'] += 1
            
            return result
            
        except Exception as e:
            logging.error(f"Error generando animación: {e}")
            # Fallback al sistema anterior
            return self.legacy_wrapper.generate_animation(command)
    
    def process_user_feedback(self, animation_id: str, feedback: Dict[str, Any]):
        """
        Procesa feedback del usuario para aprendizaje
        
        Args:
            animation_id: ID de la animación evaluada
            feedback: Diccionario con feedback del usuario
        """
        if not self.is_initialized:
            return
        
        try:
            # Calcular recompensa
            reward = self.evaluator.calculate_reward(feedback)
            
            # Entrenar agente RL
            self.rl_agent.learn_from_feedback(animation_id, reward, feedback)
            
            # Actualizar métricas
            self.session_metrics['user_feedback_count'] += 1
            self.update_satisfaction_metrics(feedback)
            
            logging.info(f"✅ Feedback procesado: reward={reward:.3f}")
            
        except Exception as e:
            logging.error(f"Error procesando feedback: {e}")
```

### 2. Agente RL (`rl_agent/dqn_agent.py`)

```python
#!/usr/bin/env python3
"""
Agente de Aprendizaje por Refuerzo para Animaciones
Implementación de Deep Q-Network (DQN)
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import random
from collections import deque
from typing import Dict, List, Tuple, Any
import logging

from .neural_networks import DQN, TargetDQN
from .experience_replay import ExperienceReplay
from .exploration_strategy import EpsilonGreedyStrategy

class RLAnimationAgent:
    """
    Agente principal de aprendizaje por refuerzo
    """
    
    def __init__(self, state_dim: int = 512, action_dim: int = 64, 
                 learning_rate: float = 0.001, device: str = None):
        
        # Configuración del dispositivo
        self.device = device or ('cuda' if torch.cuda.is_available() else 'cpu')
        logging.info(f"🖥️ Usando dispositivo: {self.device}")
        
        # Dimensiones
        self.state_dim = state_dim
        self.action_dim = action_dim
        
        # Redes neuronales
        self.q_network = DQN(state_dim, action_dim).to(self.device)
        self.target_network = TargetDQN(state_dim, action_dim).to(self.device)
        self.optimizer = optim.Adam(self.q_network.parameters(), lr=learning_rate)
        
        # Memoria de experiencias
        self.memory = ExperienceReplay(capacity=50000)
        
        # Estrategia de exploración
        self.exploration = EpsilonGreedyStrategy(
            epsilon_start=0.9,
            epsilon_end=0.01,
            epsilon_decay=0.995
        )
        
        # Parámetros de aprendizaje
        self.gamma = 0.95  # Factor de descuento
        self.batch_size = 32
        self.target_update_frequency = 100
        self.learning_step = 0
        
        # Métricas
        self.episode_rewards = deque(maxlen=1000)
        self.loss_history = deque(maxlen=1000)
        self.q_values_history = deque(maxlen=1000)
        
        # Estado interno
        self.current_state = None
        self.last_action = None
        self.last_reward = None
        
    def encode_state(self, command: str, context: Dict = None) -> torch.Tensor:
        """
        Codifica comando y contexto en estado numérico
        
        Args:
            command: Comando de animación
            context: Contexto adicional (historial, preferencias, etc.)
            
        Returns:
            Tensor de estado codificado
        """
        # Tokenizar comando
        command_tokens = self.tokenize_command(command)
        
        # Codificar contexto
        context_vector = self.encode_context(context or {})
        
        # Combinar en estado completo
        state = torch.cat([command_tokens, context_vector], dim=0)
        
        # Asegurar dimensión correcta
        if state.size(0) != self.state_dim:
            # Padding o truncamiento según sea necesario
            if state.size(0) < self.state_dim:
                padding = torch.zeros(self.state_dim - state.size(0))
                state = torch.cat([state, padding], dim=0)
            else:
                state = state[:self.state_dim]
        
        return state.to(self.device)
    
    def choose_action(self, state: torch.Tensor) -> torch.Tensor:
        """
        Selecciona acción usando estrategia ε-greedy
        
        Args:
            state: Estado actual codificado
            
        Returns:
            Acción seleccionada
        """
        with torch.no_grad():
            # Obtener valores Q
            q_values = self.q_network(state.unsqueeze(0))
            
            # Estrategia de exploración
            if self.exploration.should_explore():
                # Exploración: acción aleatoria
                action = torch.randint(0, self.action_dim, (1,)).to(self.device)
                logging.debug(f"🎲 Exploración: acción aleatoria {action.item()}")
            else:
                # Explotación: mejor acción conocida
                action = torch.argmax(q_values, dim=1)
                logging.debug(f"🎯 Explotación: mejor acción {action.item()}")
            
            # Almacenar para métricas
            self.q_values_history.append(q_values.mean().item())
            
            return action
    
    def learn_from_feedback(self, animation_id: str, reward: float, 
                          feedback: Dict[str, Any]):
        """
        Aprende de la experiencia usando el feedback del usuario
        
        Args:
            animation_id: ID de la animación
            reward: Recompensa calculada
            feedback: Feedback detallado del usuario
        """
        if self.current_state is None or self.last_action is None:
            logging.warning("⚠️ No hay estado/acción previa para aprender")
            return
        
        # Crear experiencia
        experience = {
            'state': self.current_state,
            'action': self.last_action,
            'reward': reward,
            'next_state': self.current_state,  # Simplificación para este caso
            'done': True,  # Cada animación es un episodio completo
            'feedback': feedback,
            'animation_id': animation_id
        }
        
        # Almacenar en memoria
        self.memory.store(experience)
        
        # Entrenar si hay suficientes experiencias
        if len(self.memory) >= self.batch_size:
            self.train_step()
        
        # Actualizar métricas
        self.episode_rewards.append(reward)
        
        # Actualizar estrategia de exploración
        self.exploration.update()
        
        logging.info(f"📚 Aprendizaje completado: reward={reward:.3f}, "
                    f"epsilon={self.exploration.current_epsilon:.3f}")
    
    def train_step(self):
        """
        Realiza un paso de entrenamiento usando experiencias almacenadas
        """
        # Muestrear batch de experiencias
        batch = self.memory.sample_batch(self.batch_size)
        
        if not batch:
            return
        
        # Preparar tensores
        states = torch.stack([exp['state'] for exp in batch])
        actions = torch.stack([exp['action'] for exp in batch])
        rewards = torch.tensor([exp['reward'] for exp in batch], 
                              dtype=torch.float32, device=self.device)
        next_states = torch.stack([exp['next_state'] for exp in batch])
        dones = torch.tensor([exp['done'] for exp in batch], 
                            dtype=torch.bool, device=self.device)
        
        # Calcular valores Q actuales
        current_q_values = self.q_network(states).gather(1, actions.unsqueeze(1))
        
        # Calcular valores Q objetivo
        with torch.no_grad():
            next_q_values = self.target_network(next_states).max(1)[0]
            target_q_values = rewards + (self.gamma * next_q_values * ~dones)
        
        # Calcular pérdida
        loss = nn.MSELoss()(current_q_values.squeeze(), target_q_values)
        
        # Optimización
        self.optimizer.zero_grad()
        loss.backward()
        
        # Gradient clipping para estabilidad
        torch.nn.utils.clip_grad_norm_(self.q_network.parameters(), max_norm=1.0)
        
        self.optimizer.step()
        
        # Actualizar red objetivo periódicamente
        self.learning_step += 1
        if self.learning_step % self.target_update_frequency == 0:
            self.update_target_network()
        
        # Almacenar métricas
        self.loss_history.append(loss.item())
        
        logging.debug(f"🎓 Entrenamiento: loss={loss.item():.4f}, "
                     f"step={self.learning_step}")
    
    def update_target_network(self):
        """Actualiza la red objetivo copiando pesos de la red principal"""
        self.target_network.load_state_dict(self.q_network.state_dict())
        logging.info("🔄 Red objetivo actualizada")
    
    def save_model(self, filepath: str):
        """Guarda el modelo entrenado"""
        checkpoint = {
            'q_network_state_dict': self.q_network.state_dict(),
            'target_network_state_dict': self.target_network.state_dict(),
            'optimizer_state_dict': self.optimizer.state_dict(),
            'exploration_state': self.exploration.get_state(),
            'learning_step': self.learning_step,
            'episode_rewards': list(self.episode_rewards),
            'loss_history': list(self.loss_history)
        }
        
        torch.save(checkpoint, filepath)
        logging.info(f"💾 Modelo guardado en: {filepath}")
    
    def load_model(self, filepath: str):
        """Carga un modelo previamente entrenado"""
        try:
            checkpoint = torch.load(filepath, map_location=self.device)
            
            self.q_network.load_state_dict(checkpoint['q_network_state_dict'])
            self.target_network.load_state_dict(checkpoint['target_network_state_dict'])
            self.optimizer.load_state_dict(checkpoint['optimizer_state_dict'])
            self.exploration.set_state(checkpoint['exploration_state'])
            self.learning_step = checkpoint['learning_step']
            self.episode_rewards = deque(checkpoint['episode_rewards'], maxlen=1000)
            self.loss_history = deque(checkpoint['loss_history'], maxlen=1000)
            
            logging.info(f"📂 Modelo cargado desde: {filepath}")
            return True
            
        except Exception as e:
            logging.error(f"❌ Error cargando modelo: {e}")
            return False
    
    def get_metrics(self) -> Dict[str, Any]:
        """Retorna métricas actuales del agente"""
        return {
            'average_reward': np.mean(self.episode_rewards) if self.episode_rewards else 0.0,
            'recent_reward': self.episode_rewards[-1] if self.episode_rewards else 0.0,
            'exploration_rate': self.exploration.current_epsilon,
            'learning_step': self.learning_step,
            'memory_size': len(self.memory),
            'average_loss': np.mean(self.loss_history) if self.loss_history else 0.0,
            'average_q_value': np.mean(self.q_values_history) if self.q_values_history else 0.0
        }
```

### 3. Configuración Principal (`requirements.txt`)

```txt
# Dependencias principales del sistema de IA
torch>=1.12.0
torchvision>=0.13.0
numpy>=1.21.0
matplotlib>=3.5.0
scikit-learn>=1.1.0
scipy>=1.8.0

# Interfaz de usuario
tkinter  # Incluido en Python estándar
Pillow>=9.0.0

# Recolección de datos
requests>=2.27.0
beautifulsoup4>=4.10.0
selenium>=4.1.0

# Utilidades
tqdm>=4.62.0
pyyaml>=6.0
pandas>=1.4.0
joblib>=1.1.0

# Logging y monitoreo
tensorboard>=2.8.0
wandb>=0.12.0  # Opcional para tracking avanzado

# Desarrollo y testing
pytest>=7.0.0
pytest-cov>=3.0.0
black>=22.0.0
flake8>=4.0.0

# Documentación
sphinx>=4.5.0
sphinx-rtd-theme>=1.0.0
```

### 4. Script de Instalación (`setup.py`)

```python
#!/usr/bin/env python3
"""
Script de instalación para Minecraft AI System v3.0
"""

from setuptools import setup, find_packages
import os

# Leer README
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

# Leer requirements
with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="minecraft-ai-animator",
    version="3.0.0",
    author="Minecraft AI Team",
    author_email="team@minecraftai.com",
    description="Sistema de animación con IA real para Minecraft",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/minecraft-ai/animator",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Topic :: Games/Entertainment",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=3.0.0",
            "black>=22.0.0",
            "flake8>=4.0.0",
        ],
        "docs": [
            "sphinx>=4.5.0",
            "sphinx-rtd-theme>=1.0.0",
        ],
        "gpu": [
            "torch>=1.12.0+cu116",
            "torchvision>=0.13.0+cu116",
        ]
    },
    entry_points={
        "console_scripts": [
            "minecraft-ai=core.main_ai_system:main",
            "minecraft-ai-train=scripts.train_model:main",
            "minecraft-ai-migrate=scripts.migrate_from_legacy:main",
        ],
    },
    include_package_data=True,
    package_data={
        "config": ["*.yaml"],
        "models": ["pretrained/*.pth"],
        "data": ["reference_animations/*.json"],
    },
)
```

Esta estructura proporciona:

1. **🏗️ Arquitectura Modular**: Cada componente en su propio módulo
2. **🔄 Compatibilidad**: Sistema anterior preservado en `legacy/`
3. **🧪 Testeable**: Estructura clara para pruebas unitarias
4. **📚 Documentado**: Documentación integrada en la estructura
5. **⚙️ Configurable**: Configuraciones centralizadas y flexibles
6. **🚀 Desplegable**: Scripts de instalación y migración incluidos

El nuevo sistema será completamente modular y mantendrá compatibilidad con el anterior mientras introduce capacidades de IA real.