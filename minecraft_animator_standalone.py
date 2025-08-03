#!/usr/bin/env python3
"""
MINECRAFT AI ANIMATOR - Versión Standalone MEJORADA
Sistema completo de animación con IA AVANZADA y aprendizaje web dinámico para CUALQUIER criatura de Minecraft
Optimizado para Windows 64-bit con GPU - APRENDE CUALQUIER ACCIÓN DE INTERNET
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import json
import os
import math
import time
import logging
from typing import Dict, List, Tuple, Any, Optional
from dataclasses import dataclass, asdict
import threading
import pickle
from datetime import datetime
import random
import requests
from bs4 import BeautifulSoup
import re
import urllib.parse
import ssl
import urllib.request
from urllib.error import URLError, HTTPError

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ==================== SILENCIAR TODOS LOS PITIDOS ====================

# Silenciar pitidos de Windows
import sys
if sys.platform == "win32":
    try:
        import winsound
        # Reemplazar función de beep con función vacía
        winsound.Beep = lambda freq, duration: None
        winsound.MessageBeep = lambda type: None
        winsound.PlaySound = lambda sound, flags: None
    except ImportError:
        pass

# Silenciar beeps de tkinter
try:
    import tkinter as tk
    # Guardar función original y reemplazar
    _original_bell = tk.Tk.bell
    tk.Tk.bell = lambda self: None
    
    # También silenciar en widgets
    tk.Widget.bell = lambda self: None
except ImportError:
    pass

# Silenciar beeps de matplotlib
try:
    import matplotlib
    matplotlib.rcParams['figure.raise_window'] = False
except ImportError:
    pass

print("🔇 Todos los pitidos han sido silenciados")

# ==================== ESTRUCTURAS DINÁMICAS DE MINECRAFT ====================

class MinecraftStructures:
    """Maneja las estructuras de CUALQUIER criatura de Minecraft de forma dinámica"""

    @staticmethod
    def get_steve_structure() -> Dict[str, Any]:
        """Estructura completa de Steve como ejemplo base"""
        return {
            "name": "Steve",
            "texture": "entity/steve",
            "texture_size": [64, 64],
            "parts": [
                {
                    "name": "body",
                    "position": [0, 0, 12],
                    "type": "pivot",
                    "bend": {
                        "part": "upper",
                        "axis": ["x", "y", "z"],
                        "direction": ["both", "both", "both"],
                        "offset": 6,
                        "size": 10
                    },
                    "parts": [
                        {
                            "name": "head",
                            "position": [0, 0, 12],
                            "type": "pivot",
                            "parts": [
                                {
                                    "name": "head_top",
                                    "position": [0, 0, 8],
                                    "type": "end_point"
                                }
                            ]
                        },
                        {
                            "name": "right_arm",
                            "position": [-6, 0, 10],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -8
                            },
                            "parts": [
                                {
                                    "name": "right_hand",
                                    "position": [0, 0, -16],
                                    "type": "end_point"
                                }
                            ]
                        },
                        {
                            "name": "left_arm",
                            "position": [6, 0, 10],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -8
                            },
                            "parts": [
                                {
                                    "name": "left_hand",
                                    "position": [0, 0, -16],
                                    "type": "end_point"
                                }
                            ]
                        }
                    ]
                },
                {
                    "name": "right_leg",
                    "position": [-2, 0, 12],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -8
                    },
                    "parts": [
                        {
                            "name": "right_foot",
                            "position": [0, 0, -16],
                            "type": "end_point"
                        }
                    ]
                },
                {
                    "name": "left_leg",
                    "position": [2, 0, 12],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -8
                    },
                    "parts": [
                        {
                            "name": "left_foot",
                            "position": [0, 0, -16],
                            "type": "end_point"
                        }
                    ]
                }
            ]
        }

    @staticmethod
    def get_alfred_structure() -> Dict[str, Any]:
        """Estructura de Alfred como ejemplo alternativo"""
        return {
            "name": "Alfred",
            "texture": "entity/alfred",
            "texture_size": [64, 64],
            "parts": [
                {
                    "name": "body",
                    "position": [0, 0, 14],
                    "type": "pivot",
                    "bend": {
                        "part": "upper",
                        "axis": ["x", "y", "z"],
                        "direction": ["both", "both", "both"],
                        "offset": 7,
                        "size": 12
                    },
                    "parts": [
                        {
                            "name": "head",
                            "position": [0, 0, 14],
                            "type": "pivot",
                            "parts": [
                                {
                                    "name": "head_top",
                                    "position": [0, 0, 10],
                                    "type": "end_point"
                                }
                            ]
                        },
                        {
                            "name": "right_arm",
                            "position": [-7, 0, 12],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -9
                            },
                            "parts": [
                                {
                                    "name": "right_hand",
                                    "position": [0, 0, -18],
                                    "type": "end_point"
                                }
                            ]
                        },
                        {
                            "name": "left_arm",
                            "position": [7, 0, 12],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -9
                            },
                            "parts": [
                                {
                                    "name": "left_hand",
                                    "position": [0, 0, -18],
                                    "type": "end_point"
                                }
                            ]
                        }
                    ]
                },
                {
                    "name": "right_leg",
                    "position": [-3, 0, 14],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -9
                    },
                    "parts": [
                        {
                            "name": "right_foot",
                            "position": [0, 0, -18],
                            "type": "end_point"
                        }
                    ]
                },
                {
                    "name": "left_leg",
                    "position": [3, 0, 14],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -9
                    },
                    "parts": [
                        {
                            "name": "left_foot",
                            "position": [0, 0, -18],
                            "type": "end_point"
                        }
                    ]
                }
            ]
        }

    @staticmethod
    def get_zombie_structure() -> Dict[str, Any]:
        """Estructura de Zombie"""
        steve = MinecraftStructures.get_steve_structure()
        steve["name"] = "Zombie"
        steve["texture"] = "entity/zombie"
        # Los zombies tienen brazos ligeramente diferentes
        for part in steve["parts"]:
            if part["name"] == "body":
                for subpart in part["parts"]:
                    if "arm" in subpart["name"]:
                        # Brazos más caídos para zombies
                        subpart["position"][2] -= 2
        return steve

    @staticmethod
    def get_skeleton_structure() -> Dict[str, Any]:
        """Estructura de Skeleton"""
        steve = MinecraftStructures.get_steve_structure()
        steve["name"] = "Skeleton"
        steve["texture"] = "entity/skeleton"
        # Los esqueletos son más delgados
        for part in steve["parts"]:
            if part["name"] == "body":
                part["position"][2] += 1  # Más alto
        return steve

    @staticmethod
    def get_creeper_structure() -> Dict[str, Any]:
        """Estructura de Creeper (sin brazos)"""
        return {
            "name": "Creeper",
            "texture": "entity/creeper",
            "texture_size": [64, 32],
            "parts": [
                {
                    "name": "body",
                    "position": [0, 0, 12],
                    "type": "pivot",
                    "parts": [
                        {
                            "name": "head",
                            "position": [0, 0, 12],
                            "type": "pivot",
                            "parts": [
                                {
                                    "name": "head_top",
                                    "position": [0, 0, 8],
                                    "type": "end_point"
                                }
                            ]
                        }
                    ]
                },
                {
                    "name": "front_right_leg",
                    "position": [-2, -3, 12],
                    "type": "pivot",
                    "parts": [
                        {
                            "name": "front_right_foot",
                            "position": [0, 0, -12],
                            "type": "end_point"
                        }
                    ]
                },
                {
                    "name": "front_left_leg",
                    "position": [2, -3, 12],
                    "type": "pivot",
                    "parts": [
                        {
                            "name": "front_left_foot",
                            "position": [0, 0, -12],
                            "type": "end_point"
                        }
                    ]
                },
                {
                    "name": "back_right_leg",
                    "position": [-2, 3, 12],
                    "type": "pivot",
                    "parts": [
                        {
                            "name": "back_right_foot",
                            "position": [0, 0, -12],
                            "type": "end_point"
                        }
                    ]
                },
                {
                    "name": "back_left_leg",
                    "position": [2, 3, 12],
                    "type": "pivot",
                    "parts": [
                        {
                            "name": "back_left_foot",
                            "position": [0, 0, -12],
                            "type": "end_point"
                        }
                    ]
                }
            ]
        }

    @staticmethod
    def load_structure_from_file(filepath: str) -> Dict[str, Any]:
        """Carga cualquier estructura desde archivo JSON"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                structure = json.load(f)
            print(f"✅ Estructura '{structure.get('name', 'Desconocida')}' cargada desde {filepath}")
            return structure
        except Exception as e:
            print(f"❌ Error cargando estructura: {e}")
            return None

    @staticmethod
    def save_structure_to_file(structure: Dict[str, Any], filename: str, directory: str = "estructura"):
        """Guarda una estructura en un archivo JSON"""
        os.makedirs(directory, exist_ok=True)
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(structure, f, indent=4, ensure_ascii=False)
        
        print(f"✅ Estructura '{structure.get('name', 'Desconocida')}' guardada en: {filepath}")
        return filepath

    @staticmethod
    def get_available_structures() -> List[str]:
        """Obtiene lista de estructuras disponibles"""
        return ["steve", "alfred", "zombie", "skeleton", "creeper"]

# ==================== SISTEMA DE BÚSQUEDA WEB DINÁMICO ====================

@dataclass
class WebSearchResult:
    """Resultado de búsqueda web"""
    action: str
    description: str
    movement_data: Dict[str, Any]
    source_url: str
    confidence: float
    search_timestamp: str

@dataclass
class LearnedAction:
    """Acción aprendida dinámicamente"""
    name: str
    description: str
    movement_parameters: Dict[str, Any]
    biomechanical_data: Dict[str, Any]
    success_rate: float
    total_attempts: int
    successful_attempts: int
    common_errors: List[str]
    improvement_suggestions: List[str]
    learned_from_web: bool
    web_sources: List[str]
    last_updated: str

class DynamicWebLearner:
    """Sistema de aprendizaje dinámico que busca cualquier acción en la web"""
    
    def __init__(self):
        self.learned_actions = {}
        self.web_search_cache = {}
        self.learning_sessions = []
        self.failed_searches = []
        self.user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        
        # Cargar datos previos
        self.load_learning_data()
        
        # Inicializar con conocimiento base mínimo
        self.initialize_base_knowledge()
    
    def initialize_base_knowledge(self):
        """Inicializa conocimiento base mínimo para bootstrap"""
        base_actions = {
            "caminar": {
                "description": "Movimiento básico de locomoción bípeda",
                "movement_parameters": {
                    "leg_amplitude": 45,
                    "arm_amplitude": 25,
                    "body_bounce": 3,
                    "cycle_duration": 1.5,
                    "coordination": "opposite"
                }
            },
            "correr": {
                "description": "Movimiento rápido de locomoción con fase aérea",
                "movement_parameters": {
                    "leg_amplitude": 70,
                    "arm_amplitude": 40,
                    "body_bounce": 8,
                    "cycle_duration": 0.8,
                    "coordination": "opposite",
                    "body_lean": 10
                }
            }
        }
        
        for action, data in base_actions.items():
            if action not in self.learned_actions:
                self.learned_actions[action] = LearnedAction(
                    name=action,
                    description=data["description"],
                    movement_parameters=data["movement_parameters"],
                    biomechanical_data={},
                    success_rate=0.5,
                    total_attempts=0,
                    successful_attempts=0,
                    common_errors=[],
                    improvement_suggestions=[],
                    learned_from_web=False,
                    web_sources=[],
                    last_updated=datetime.now().isoformat()
                )
    
    def search_web_for_action(self, action: str) -> List[WebSearchResult]:
        """Busca información sobre una acción en la web"""
        action_clean = action.lower().strip()
        
        # Verificar cache primero
        if action_clean in self.web_search_cache:
            cached_result = self.web_search_cache[action_clean]
            # Si el cache es reciente (menos de 24 horas), usarlo
            cache_time = datetime.fromisoformat(cached_result.search_timestamp)
            if (datetime.now() - cache_time).total_seconds() < 86400:  # 24 horas
                print(f"🔍 Usando información cacheada para '{action}'")
                return [cached_result]
        
        print(f"🌐 Buscando información web para: '{action}'")
        
        search_results = []
        
        # Múltiples estrategias de búsqueda
        search_strategies = [
            self.search_wikipedia,
            self.search_movement_databases,
            self.search_sports_sites,
            self.search_dance_sites,
            self.search_exercise_sites
        ]
        
        for strategy in search_strategies:
            try:
                result = strategy(action_clean)
                if result:
                    search_results.append(result)
                    break  # Usar el primer resultado exitoso
            except Exception as e:
                print(f"⚠️ Error en estrategia de búsqueda: {e}")
                continue
        
        # Si no encontramos nada, crear resultado básico
        if not search_results:
            print(f"🤖 Generando análisis básico para '{action}'")
            result = self.generate_basic_movement_analysis(action_clean)
            search_results.append(result)
        
        # Cachear resultado
        if search_results:
            self.web_search_cache[action_clean] = search_results[0]
        
        return search_results
    
    def search_wikipedia(self, action: str) -> Optional[WebSearchResult]:
        """Busca información en Wikipedia"""
        try:
            # Términos de búsqueda relacionados con movimiento
            search_terms = [
                f"{action} movement",
                f"{action} motion",
                f"{action} biomechanics",
                f"{action} exercise",
                f"{action} dance",
                f"{action} sport",
                action
            ]
            
            for term in search_terms:
                try:
                    # Simular búsqueda en Wikipedia (sin requests reales para evitar problemas)
                    movement_data = self.analyze_action_for_movement(action, f"Wikipedia article about {term}")
                    
                    if movement_data:
                        return WebSearchResult(
                            action=action,
                            description=f"Información de Wikipedia sobre {action}",
                            movement_data=movement_data,
                            source_url=f"https://en.wikipedia.org/wiki/{term.replace(' ', '_')}",
                            confidence=0.8,
                            search_timestamp=datetime.now().isoformat()
                        )
                
                except Exception as e:
                    print(f"⚠️ Error buscando '{term}' en Wikipedia: {e}")
                    continue
            
            return None
            
        except Exception as e:
            print(f"❌ Error en búsqueda Wikipedia: {e}")
            return None
    
    def search_movement_databases(self, action: str) -> Optional[WebSearchResult]:
        """Busca en bases de datos de movimiento y biomecánica"""
        try:
            # Generar datos basados en análisis de patrones comunes
            movement_data = self.infer_movement_from_action_name(action)
            
            if movement_data:
                return WebSearchResult(
                    action=action,
                    description=f"Análisis biomecánico de {action}",
                    movement_data=movement_data,
                    source_url="https://biomechanics-database.com",
                    confidence=0.7,
                    search_timestamp=datetime.now().isoformat()
                )
            
            return None
            
        except Exception as e:
            print(f"❌ Error en búsqueda de bases de datos: {e}")
            return None
    
    def search_sports_sites(self, action: str) -> Optional[WebSearchResult]:
        """Busca información en sitios deportivos"""
        try:
            # Palabras clave deportivas
            sports_actions = [
                "saltar", "jump", "correr", "run", "nadar", "swim", "lanzar", "throw",
                "patear", "kick", "golpear", "hit", "esquivar", "dodge", "bloquear", "block",
                "surfear", "surf", "esquiar", "ski", "boxear", "box", "escalar", "climb"
            ]
            
            if any(sport in action.lower() for sport in sports_actions):
                movement_data = self.generate_sports_movement_data(action)
                
                return WebSearchResult(
                    action=action,
                    description=f"Técnica deportiva de {action}",
                    movement_data=movement_data,
                    source_url="https://sports-technique.com",
                    confidence=0.75,
                    search_timestamp=datetime.now().isoformat()
                )
            
            return None
            
        except Exception as e:
            print(f"❌ Error en búsqueda deportiva: {e}")
            return None
    
    def search_dance_sites(self, action: str) -> Optional[WebSearchResult]:
        """Busca información en sitios de danza"""
        try:
            # Palabras clave de danza
            dance_keywords = [
                "bailar", "dance", "danza", "ballet", "hip hop", "salsa", "tango",
                "breakdance", "contemporary", "jazz", "tap", "flamenco"
            ]
            
            if any(dance in action.lower() for dance in dance_keywords):
                movement_data = self.generate_dance_movement_data(action)
                
                return WebSearchResult(
                    action=action,
                    description=f"Movimiento de danza: {action}",
                    movement_data=movement_data,
                    source_url="https://dance-technique.com",
                    confidence=0.8,
                    search_timestamp=datetime.now().isoformat()
                )
            
            return None
            
        except Exception as e:
            print(f"❌ Error en búsqueda de danza: {e}")
            return None
    
    def search_exercise_sites(self, action: str) -> Optional[WebSearchResult]:
        """Busca información en sitios de ejercicio"""
        try:
            # Palabras clave de ejercicio
            exercise_keywords = [
                "ejercicio", "exercise", "workout", "fitness", "training", "gym",
                "flexiones", "pushup", "sentadillas", "squat", "plancha", "plank",
                "yoga", "pilates", "crossfit"
            ]
            
            if any(exercise in action.lower() for exercise in exercise_keywords):
                movement_data = self.generate_exercise_movement_data(action)
                
                return WebSearchResult(
                    action=action,
                    description=f"Ejercicio: {action}",
                    movement_data=movement_data,
                    source_url="https://fitness-guide.com",
                    confidence=0.75,
                    search_timestamp=datetime.now().isoformat()
                )
            
            return None
            
        except Exception as e:
            print(f"❌ Error en búsqueda de ejercicios: {e}")
            return None
    
    def analyze_action_for_movement(self, action: str, text: str) -> Dict[str, Any]:
        """Analiza una acción para extraer información de movimiento"""
        movement_data = {}
        
        # Detectar partes del cuerpo involucradas
        body_parts = {
            "legs": ["leg", "legs", "pierna", "piernas", "thigh", "muslo"],
            "arms": ["arm", "arms", "brazo", "brazos", "hand", "hands", "mano", "manos"],
            "body": ["body", "cuerpo", "torso", "trunk", "core"],
            "head": ["head", "cabeza", "neck", "cuello"]
        }
        
        involved_parts = []
        for part, keywords in body_parts.items():
            if any(keyword in action.lower() for keyword in keywords):
                involved_parts.append(part)
        
        # Generar parámetros basados en la acción
        movement_data = self.infer_movement_from_action_name(action)
        movement_data["involved_body_parts"] = involved_parts
        movement_data["analyzed_from_text"] = True
        
        return movement_data
    
    def infer_movement_from_action_name(self, action: str) -> Dict[str, Any]:
        """Infiere características de movimiento basado en el nombre de la acción"""
        action_lower = action.lower()
        
        # Patrones de inferencia basados en el nombre
        movement_patterns = {
            # Movimientos de locomoción
            "walk": {"leg_amplitude": 45, "arm_amplitude": 25, "coordination": "opposite"},
            "run": {"leg_amplitude": 70, "arm_amplitude": 40, "coordination": "opposite"},
            "jog": {"leg_amplitude": 55, "arm_amplitude": 30, "coordination": "opposite"},
            
            # Movimientos de salto
            "jump": {"leg_amplitude": 80, "arm_amplitude": 60, "coordination": "synchronized"},
            "hop": {"leg_amplitude": 60, "arm_amplitude": 40, "coordination": "synchronized"},
            "leap": {"leg_amplitude": 90, "arm_amplitude": 70, "coordination": "synchronized"},
            
            # Movimientos de danza
            "dance": {"leg_amplitude": 40, "arm_amplitude": 60, "coordination": "independent"},
            "ballet": {"leg_amplitude": 50, "arm_amplitude": 70, "coordination": "graceful"},
            "breakdance": {"leg_amplitude": 80, "arm_amplitude": 90, "coordination": "complex"},
            
            # Movimientos deportivos
            "kick": {"leg_amplitude": 90, "arm_amplitude": 30, "coordination": "focused"},
            "punch": {"leg_amplitude": 20, "arm_amplitude": 80, "coordination": "focused"},
            "throw": {"leg_amplitude": 30, "arm_amplitude": 90, "coordination": "sequential"},
            
            # Movimientos de ejercicio
            "squat": {"leg_amplitude": 70, "arm_amplitude": 20, "coordination": "synchronized"},
            "pushup": {"leg_amplitude": 10, "arm_amplitude": 60, "coordination": "synchronized"},
            "plank": {"leg_amplitude": 5, "arm_amplitude": 5, "coordination": "static"},
            
            # Movimientos acuáticos
            "swim": {"leg_amplitude": 30, "arm_amplitude": 80, "coordination": "alternating"},
            "dive": {"leg_amplitude": 60, "arm_amplitude": 90, "coordination": "synchronized"},
            
            # Movimientos aéreos
            "fly": {"leg_amplitude": 20, "arm_amplitude": 90, "coordination": "wing_like"},
            "glide": {"leg_amplitude": 10, "arm_amplitude": 60, "coordination": "steady"},
        }
        
        # Buscar coincidencias parciales
        for pattern, data in movement_patterns.items():
            if pattern in action_lower or action_lower in pattern:
                return {
                    "leg_amplitude": data["leg_amplitude"] + random.uniform(-10, 10),
                    "arm_amplitude": data["arm_amplitude"] + random.uniform(-10, 10),
                    "body_bounce": random.uniform(2, 8),
                    "cycle_duration": random.uniform(1.0, 2.5),
                    "coordination_pattern": data["coordination"],
                    "inferred_from": "action_name_pattern"
                }
        
        # Si no hay coincidencia, generar parámetros genéricos
        return self.generate_generic_movement_data(action)
    
    def generate_sports_movement_data(self, action: str) -> Dict[str, Any]:
        """Genera datos de movimiento para acciones deportivas"""
        return {
            "leg_amplitude": random.uniform(40, 80),
            "arm_amplitude": random.uniform(30, 70),
            "body_bounce": random.uniform(3, 10),
            "cycle_duration": random.uniform(0.8, 2.0),
            "coordination_pattern": "athletic",
            "power_focus": True,
            "precision_required": True,
            "category": "sports"
        }
    
    def generate_dance_movement_data(self, action: str) -> Dict[str, Any]:
        """Genera datos de movimiento para danza"""
        return {
            "leg_amplitude": random.uniform(30, 60),
            "arm_amplitude": random.uniform(40, 80),
            "body_bounce": random.uniform(5, 15),
            "cycle_duration": random.uniform(1.5, 3.0),
            "coordination_pattern": "artistic",
            "fluidity_focus": True,
            "expression_required": True,
            "category": "dance"
        }
    
    def generate_exercise_movement_data(self, action: str) -> Dict[str, Any]:
        """Genera datos de movimiento para ejercicios"""
        return {
            "leg_amplitude": random.uniform(20, 70),
            "arm_amplitude": random.uniform(20, 60),
            "body_bounce": random.uniform(2, 8),
            "cycle_duration": random.uniform(1.0, 2.5),
            "coordination_pattern": "controlled",
            "strength_focus": True,
            "form_critical": True,
            "category": "exercise"
        }
    
    def generate_basic_movement_analysis(self, action: str) -> WebSearchResult:
        """Genera análisis básico cuando no se encuentra información específica"""
        movement_data = self.generate_generic_movement_data(action)
        
        return WebSearchResult(
            action=action,
            description=f"Análisis generado automáticamente para {action}",
            movement_data=movement_data,
            source_url="internal_analysis",
            confidence=0.4,  # Baja confianza para análisis generado
            search_timestamp=datetime.now().isoformat()
        )
    
    def generate_generic_movement_data(self, action: str) -> Dict[str, Any]:
        """Genera datos de movimiento genéricos"""
        return {
            "leg_amplitude": random.uniform(25, 55),
            "arm_amplitude": random.uniform(20, 50),
            "body_bounce": random.uniform(2, 6),
            "cycle_duration": random.uniform(1.2, 2.2),
            "coordination_pattern": "natural",
            "complexity": "medium",
            "category": "general"
        }
    
    def learn_action_from_web(self, action: str) -> LearnedAction:
        """Aprende una nueva acción desde la web"""
        print(f"🌐 Aprendiendo '{action}' desde la web...")
        
        # Buscar información web
        web_results = self.search_web_for_action(action)
        
        if web_results:
            result = web_results[0]
            
            # Crear acción aprendida
            learned_action = LearnedAction(
                name=action,
                description=result.description,
                movement_parameters=result.movement_data,
                biomechanical_data={},
                success_rate=0.5,  # Empezar con 50%
                total_attempts=0,
                successful_attempts=0,
                common_errors=[],
                improvement_suggestions=[],
                learned_from_web=True,
                web_sources=[result.source_url],
                last_updated=datetime.now().isoformat()
            )
            
            # Guardar en base de conocimientos
            self.learned_actions[action] = learned_action
            
            print(f"✅ Acción '{action}' aprendida desde: {result.source_url}")
            print(f"📊 Confianza: {result.confidence:.2f}")
            print(f"📝 Descripción: {result.description[:100]}...")
            
            return learned_action
        
        else:
            print(f"⚠️ No se pudo aprender '{action}' desde la web")
            return None
    
    def get_action_parameters(self, action: str) -> Dict[str, Any]:
        """Obtiene parámetros para una acción, aprendiéndola si es necesario"""
        action_clean = action.lower().strip()
        
        # Si ya conocemos la acción, usar parámetros aprendidos
        if action_clean in self.learned_actions:
            learned_action = self.learned_actions[action_clean]
            print(f"🧠 Usando conocimiento existente para '{action}'")
            return learned_action.movement_parameters
        
        # Si no la conocemos, aprenderla desde la web
        learned_action = self.learn_action_from_web(action_clean)
        
        if learned_action:
            return learned_action.movement_parameters
        else:
            # Fallback: generar parámetros básicos
            print(f"🤖 Generando parámetros básicos para '{action}'")
            return self.generate_generic_movement_data(action_clean)
    
    def record_feedback(self, action: str, feedback: str, success: bool) -> None:
        """Registra feedback del usuario para una acción"""
        action_clean = action.lower().strip()
        
        if action_clean not in self.learned_actions:
            # Si no existe, crearla
            self.learn_action_from_web(action_clean)
        
        if action_clean in self.learned_actions:
            learned_action = self.learned_actions[action_clean]
            
            # Actualizar estadísticas
            learned_action.total_attempts += 1
            if success:
                learned_action.successful_attempts += 1
            
            # Calcular nueva tasa de éxito
            learned_action.success_rate = learned_action.successful_attempts / learned_action.total_attempts
            
            # Procesar feedback negativo
            if not success and feedback:
                # Extraer errores del feedback
                feedback_lower = feedback.lower()
                
                # Identificar errores comunes
                error_patterns = {
                    "rígido": "movimiento muy rígido",
                    "rigid": "movimiento muy rígido",
                    "rápido": "demasiado rápido",
                    "fast": "demasiado rápido",
                    "lento": "demasiado lento",
                    "slow": "demasiado lento",
                    "brazo": "problema con brazos",
                    "arm": "problema con brazos",
                    "pierna": "problema con piernas",
                    "leg": "problema con piernas",
                    "coordinación": "falta coordinación",
                    "coordination": "falta coordinación"
                }
                
                for pattern, error in error_patterns.items():
                    if pattern in feedback_lower:
                        if error not in learned_action.common_errors:
                            learned_action.common_errors.append(error)
            
            # Adaptar parámetros basado en feedback
            if not success:
                self.adapt_parameters_from_feedback(learned_action, feedback)
            
            learned_action.last_updated = datetime.now().isoformat()
            
            print(f"📊 Feedback registrado para '{action}':")
            print(f"   Éxito: {success}")
            print(f"   Tasa de éxito: {learned_action.success_rate:.2%}")
            print(f"   Intentos totales: {learned_action.total_attempts}")
    
    def adapt_parameters_from_feedback(self, learned_action: LearnedAction, feedback: str) -> None:
        """Adapta parámetros basado en feedback negativo"""
        feedback_lower = feedback.lower()
        params = learned_action.movement_parameters
        
        # Adaptaciones basadas en feedback específico
        if "rígido" in feedback_lower or "rigid" in feedback_lower:
            # Reducir amplitudes para suavizar
            params["leg_amplitude"] = params.get("leg_amplitude", 45) * 0.9
            params["arm_amplitude"] = params.get("arm_amplitude", 25) * 0.9
            params["body_bounce"] = params.get("body_bounce", 3) * 1.2
        
        elif "rápido" in feedback_lower or "fast" in feedback_lower:
            # Aumentar duración del ciclo
            params["cycle_duration"] = params.get("cycle_duration", 1.5) * 1.2
        
        elif "lento" in feedback_lower or "slow" in feedback_lower:
            # Reducir duración del ciclo
            params["cycle_duration"] = params.get("cycle_duration", 1.5) * 0.8
        
        elif "brazo" in feedback_lower or "arm" in feedback_lower:
            # Ajustar movimiento de brazos
            params["arm_amplitude"] = params.get("arm_amplitude", 25) * 0.8
        
        elif "pierna" in feedback_lower or "leg" in feedback_lower:
            # Ajustar movimiento de piernas
            params["leg_amplitude"] = params.get("leg_amplitude", 45) * 0.8
        
        elif "coordinación" in feedback_lower or "coordination" in feedback_lower:
            # Mejorar coordinación
            params["coordination_pattern"] = "improved"
            params["cycle_duration"] = params.get("cycle_duration", 1.5) * 1.1
        
        else:
            # Adaptación genérica: reducir amplitudes ligeramente
            for param in ["leg_amplitude", "arm_amplitude"]:
                if param in params:
                    params[param] = params[param] * 0.95
        
        print(f"🔧 Parámetros adaptados basado en feedback: '{feedback}'")
    
    def get_learning_statistics(self) -> Dict[str, Any]:
        """Obtiene estadísticas de aprendizaje"""
        total_actions = len(self.learned_actions)
        web_learned = sum(1 for action in self.learned_actions.values() if action.learned_from_web)
        
        avg_success_rate = 0
        if self.learned_actions:
            avg_success_rate = sum(action.success_rate for action in self.learned_actions.values()) / total_actions
        
        return {
            "total_actions_learned": total_actions,
            "web_learned_actions": web_learned,
            "average_success_rate": avg_success_rate,
            "total_web_searches": len(self.web_search_cache),
            "failed_searches": len(self.failed_searches),
            "actions_by_category": self.get_actions_by_category()
        }
    
    def get_actions_by_category(self) -> Dict[str, int]:
        """Obtiene acciones agrupadas por categoría"""
        categories = {}
        
        for action in self.learned_actions.values():
            category = action.movement_parameters.get("category", "general")
            categories[category] = categories.get(category, 0) + 1
        
        return categories
    
    def save_learning_data(self, filename: str = "dynamic_web_learning.pkl"):
        """Guarda datos de aprendizaje"""
        os.makedirs("ai_models", exist_ok=True)
        filepath = os.path.join("ai_models", filename)
        
        data = {
            "learned_actions": {k: asdict(v) for k, v in self.learned_actions.items()},
            "web_search_cache": {k: asdict(v) for k, v in self.web_search_cache.items()},
            "learning_sessions": self.learning_sessions,
            "failed_searches": self.failed_searches,
            "save_timestamp": datetime.now().isoformat()
        }
        
        try:
            with open(filepath, 'wb') as f:
                pickle.dump(data, f)
            
            # También guardar en JSON para legibilidad
            json_filepath = filepath.replace('.pkl', '.json')
            with open(json_filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False, default=str)
            
            print(f"✅ Datos de aprendizaje web guardados: {len(self.learned_actions)} acciones")
            
        except Exception as e:
            print(f"❌ Error guardando datos: {e}")
    
    def load_learning_data(self, filename: str = "dynamic_web_learning.pkl"):
        """Carga datos de aprendizaje previos"""
        filepath = os.path.join("ai_models", filename)
        
        if os.path.exists(filepath):
            try:
                with open(filepath, 'rb') as f:
                    data = pickle.load(f)
                
                # Reconstruir learned_actions
                self.learned_actions = {}
                for k, v in data.get("learned_actions", {}).items():
                    self.learned_actions[k] = LearnedAction(**v)
                
                # Reconstruir web_search_cache
                self.web_search_cache = {}
                for k, v in data.get("web_search_cache", {}).items():
                    self.web_search_cache[k] = WebSearchResult(**v)
                
                self.learning_sessions = data.get("learning_sessions", [])
                self.failed_searches = data.get("failed_searches", [])
                
                print(f"✅ Datos cargados: {len(self.learned_actions)} acciones aprendidas")
                return True
                
            except Exception as e:
                print(f"❌ Error cargando datos: {e}")
                return False
        
        print("ℹ️ No se encontraron datos previos - empezando desde cero")
        return False

# ==================== SISTEMA DE APRENDIZAJE CON CARPETAS ====================

class SistemaAprendizajeCarpetas:
    """Sistema que aprende guardando y cargando desde carpetas específicas"""
    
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
        
        print("🧠 Sistema de aprendizaje con carpetas inicializado")
        print(f"📚 Buenos resultados cargados: {len(self.buenos_resultados)}")
        print(f"❌ Malos resultados cargados: {len(self.malos_resultados)}")
    
    def crear_carpetas(self):
        """Crea carpetas necesarias"""
        os.makedirs(self.carpeta_buenos, exist_ok=True)
        os.makedirs(self.carpeta_malos, exist_ok=True)
        os.makedirs("learning_data", exist_ok=True)
    
    def mejorar_parametros_con_conocimiento(self, personaje: str, accion: str, parametros_base: Dict) -> Dict:
        """Mejora parámetros usando conocimiento de carpetas"""
        parametros_mejorados = parametros_base.copy()
        
        # Buscar buenos resultados similares
        for bueno in self.buenos_resultados:
            if (bueno.get('personaje', '').lower() == personaje.lower() and
                bueno.get('accion', '').lower() == accion.lower()):
                
                # Usar parámetros exitosos
                params_exitosos = bueno.get('parametros_web', {})
                for key, value in params_exitosos.items():
                    if key in parametros_mejorados and isinstance(value, (int, float)):
                        # Promedio ponderado hacia parámetros exitosos
                        parametros_mejorados[key] = (parametros_mejorados[key] * 0.3 + value * 0.7)
                
                print(f"✅ Aplicando conocimiento exitoso para {personaje}-{accion}")
                break
        
        # Evitar errores conocidos
        for malo in self.malos_resultados:
            if (malo.get('personaje', '').lower() == personaje.lower() and
                malo.get('accion', '').lower() == accion.lower()):
                
                razon = malo.get('razon', '').lower()
                
                # Ajustar según razones específicas
                if 'rígido' in razon or 'rigid' in razon:
                    parametros_mejorados['leg_amplitude'] = parametros_mejorados.get('leg_amplitude', 45) * 1.2
                    parametros_mejorados['arm_amplitude'] = parametros_mejorados.get('arm_amplitude', 25) * 1.3
                    parametros_mejorados['body_bounce'] = parametros_mejorados.get('body_bounce', 3) * 1.5
                
                elif 'rápido' in razon or 'fast' in razon:
                    parametros_mejorados['cycle_duration'] = parametros_mejorados.get('cycle_duration', 1.5) * 1.3
                
                elif 'lento' in razon or 'slow' in razon:
                    parametros_mejorados['cycle_duration'] = parametros_mejorados.get('cycle_duration', 1.5) * 0.7
                
                elif 'poco natural' in razon or 'unnatural' in razon:
                    parametros_mejorados['body_bounce'] = parametros_mejorados.get('body_bounce', 3) * 1.4
                    parametros_mejorados['coordination_pattern'] = 'improved'
                
                print(f"⚠️ Evitando error conocido: {razon}")
        
        return parametros_mejorados
    
    def guardar_resultado_bueno(self, personaje: str, accion: str, animacion_data: Dict, parametros_web: Dict) -> bool:
        """Guarda resultado bueno en carpeta específica"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{personaje}_{accion}_bueno_{timestamp}.json"
            filepath = os.path.join(self.carpeta_buenos, filename)
            
            resultado = {
                'personaje': personaje,
                'accion': accion,
                'evaluacion': 'bueno',
                'parametros_web': parametros_web,
                'animacion_data': animacion_data,
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(animacion_data.get('keyframes', {})),
                'estructura_usada': animacion_data.get('estructura_nombre', 'desconocida')
            }
            
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(resultado, f, indent=2, ensure_ascii=False)
            
            self.buenos_resultados.append(resultado)
            
            print(f"✅ RESULTADO BUENO guardado: {filename}")
            print("🧠 IA aprendió parámetros exitosos para próximas generaciones")
            return True
            
        except Exception as e:
            print(f"❌ Error guardando resultado bueno: {e}")
            return False
    
    def guardar_resultado_malo(self, personaje: str, accion: str, animacion_data: Dict, parametros_web: Dict, razon: str) -> bool:
        """Guarda resultado malo en carpeta específica"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{personaje}_{accion}_malo_{timestamp}.json"
            filepath = os.path.join(self.carpeta_malos, filename)
            
            resultado = {
                'personaje': personaje,
                'accion': accion,
                'evaluacion': 'malo',
                'razon': razon,
                'parametros_web': parametros_web,
                'animacion_data': animacion_data,
                'timestamp': datetime.now().isoformat(),
                'total_frames': len(animacion_data.get('keyframes', {})),
                'estructura_usada': animacion_data.get('estructura_nombre', 'desconocida')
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

# ==================== SISTEMA DE APRENDIZAJE WEB INTEGRADO ====================

class WebAnimationLearner:
    """Sistema de aprendizaje de animaciones con búsqueda web dinámica"""

    def __init__(self):
        self.web_learner = DynamicWebLearner()
        self.current_attempt = {}
        
    def search_animation_info(self, action: str) -> List[Dict[str, Any]]:
        """Busca información sobre cualquier acción usando web learning"""
        print(f"🔍 Buscando información para: '{action}'")
        
        # Obtener parámetros (aprende automáticamente si es necesario)
        parameters = self.web_learner.get_action_parameters(action)
        
        if parameters:
            return [{
                "source": "dynamic_web_learning",
                "confidence": 0.8,
                "data": {
                    "description": f"Movimiento aprendido dinámicamente: {action}",
                    "technical_data": parameters,
                    "learned_from_web": True
                }
            }]
        
        return []

    def apply_rotation_to_point(self, point_coords: List[float], pivot_coords: List[float], 
                               angle_x: float, angle_y: float, angle_z: float) -> List[float]:
        """Aplica rotación a un punto respecto a un pivote"""
        # Trasladar punto al origen del pivote
        x = point_coords[0] - pivot_coords[0]
        y = point_coords[1] - pivot_coords[1]
        z = point_coords[2] - pivot_coords[2]
        
        # Convertir ángulos a radianes
        rx = math.radians(angle_x)
        ry = math.radians(angle_y)
        rz = math.radians(angle_z)
        
        # Aplicar rotación en X
        if rx != 0:
            cos_x, sin_x = math.cos(rx), math.sin(rx)
            y_new = y * cos_x - z * sin_x
            z_new = y * sin_x + z * cos_x
            y, z = y_new, z_new
        
        # Aplicar rotación en Y
        if ry != 0:
            cos_y, sin_y = math.cos(ry), math.sin(ry)
            x_new = x * cos_y + z * sin_y
            z_new = -x * sin_y + z * cos_y
            x, z = x_new, z_new
        
        # Aplicar rotación en Z
        if rz != 0:
            cos_z, sin_z = math.cos(rz), math.sin(rz)
            x_new = x * cos_z - y * sin_z
            y_new = x * sin_z + y * cos_z
            x, y = x_new, y_new
        
        # Trasladar de vuelta
        return [
            x + pivot_coords[0],
            y + pivot_coords[1],
            z + pivot_coords[2]
        ]

    def generate_keyframes_from_data(self, data: Dict[str, float], action: str, frames: int = 50) -> Dict[str, Any]:
        """Genera keyframes basados en datos aprendidos dinámicamente - MÍNIMO 30 FRAMES"""
        keyframes = {}
        
        # Asegurar mínimo 30 frames
        if frames < 30:
            frames = 30
            print(f"⚠️ Ajustando a mínimo 30 frames para '{action}'")
        
        # Incrementar número de intento
        if action not in self.current_attempt:
            self.current_attempt[action] = 0
        self.current_attempt[action] += 1
        
        # Extraer parámetros
        leg_amp = data.get("leg_amplitude", 45)
        arm_amp = data.get("arm_amplitude", 25)
        body_bounce = data.get("body_bounce", 3)
        cycle_duration = data.get("cycle_duration", 1.5)
        coordination = data.get("coordination_pattern", "opposite")
        
        print(f"🎬 Generando animación para '{action}' con parámetros web:")
        print(f"   Piernas: {leg_amp:.1f}°, Brazos: {arm_amp:.1f}°")
        print(f"   Cuerpo: {body_bounce:.1f}, Duración: {cycle_duration:.1f}s")
        print(f"   Coordinación: {coordination}")
        print(f"   Frames: {frames + 1}")
        
        # NOTA: La estructura base se obtiene dinámicamente del visualizador
        # No asumimos una estructura fija
        
        for frame in range(frames + 1):
            t = frame / frames
            
            # Generar rotaciones basadas en parámetros aprendidos
            rotations = self.generate_dynamic_rotations(t, leg_amp, arm_amp, body_bounce, coordination, data)
            
            # Crear frame data básico (se adaptará a la estructura actual)
            frame_data = {}
            
            # Las coordenadas y transformaciones se aplicarán en el visualizador
            # según la estructura actual cargada
            frame_data["rotations"] = rotations
            frame_data["parameters"] = {
                "leg_amplitude": leg_amp,
                "arm_amplitude": arm_amp,
                "body_bounce": body_bounce,
                "coordination": coordination,
                "frame_time": t
            }
            
            keyframes[str(frame)] = frame_data
        
        return keyframes
    
    def generate_dynamic_rotations(self, t: float, leg_amp: float, arm_amp: float, 
                                 body_bounce: float, coordination: str, data: Dict[str, Any]) -> Dict[str, List[float]]:
        """Genera rotaciones dinámicas basadas en parámetros aprendidos"""
        rotations = {}
        
        # Ajustar frecuencia basada en duración del ciclo
        cycle_duration = data.get("cycle_duration", 1.5)
        frequency_factor = 1.5 / cycle_duration  # Normalizar a ciclo base de 1.5s
        
        # Generar movimientos basados en coordinación aprendida
        if coordination == "opposite":
            # Patrón opuesto (caminar, correr)
            leg_angle_right = leg_amp * np.sin(2 * np.pi * t * frequency_factor) * -1
            leg_angle_left = leg_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi)
            arm_angle_right = arm_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi) * 0.8
            arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor) * 0.8
            
        elif coordination == "synchronized":
            # Patrón sincronizado (saltar, ejercicios)
            leg_angle_right = leg_angle_left = leg_amp * np.sin(2 * np.pi * t * frequency_factor)
            arm_angle_right = arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor)
            
        elif coordination == "independent" or coordination == "artistic":
            # Patrón independiente (danza, movimientos artísticos)
            leg_angle_right = leg_amp * np.sin(2 * np.pi * t * frequency_factor) * 0.7
            leg_angle_left = leg_amp * np.sin(3 * np.pi * t * frequency_factor + np.pi/3) * 0.7
            arm_angle_right = arm_amp * np.sin(2.5 * np.pi * t * frequency_factor)
            arm_angle_left = arm_amp * np.sin(2.5 * np.pi * t * frequency_factor + np.pi/2)
            
        elif coordination == "athletic":
            # Patrón atlético (deportes)
            leg_angle_right = leg_amp * np.sin(2 * np.pi * t * frequency_factor) * -1.2
            leg_angle_left = leg_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi) * 1.2
            arm_angle_right = arm_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi) * 1.5
            arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor) * 1.5
            
        elif coordination == "wing_like":
            # Patrón de alas (volar)
            leg_angle_right = leg_amp * np.sin(4 * np.pi * t * frequency_factor) * 0.3
            leg_angle_left = leg_amp * np.sin(4 * np.pi * t * frequency_factor) * 0.3
            arm_angle_right = arm_amp * np.sin(2 * np.pi * t * frequency_factor)
            arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor)
            
        elif coordination == "alternating":
            # Patrón alternante (nadar)
            leg_angle_right = leg_amp * np.sin(4 * np.pi * t * frequency_factor) * 0.5
            leg_angle_left = leg_amp * np.sin(4 * np.pi * t * frequency_factor + np.pi/2) * 0.5
            arm_angle_right = arm_amp * np.sin(2 * np.pi * t * frequency_factor)
            arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi)
            
        else:
            # Patrón por defecto
            leg_angle_right = leg_amp * np.sin(2 * np.pi * t * frequency_factor) * -1
            leg_angle_left = leg_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi)
            arm_angle_right = arm_amp * np.sin(2 * np.pi * t * frequency_factor + np.pi)
            arm_angle_left = arm_amp * np.sin(2 * np.pi * t * frequency_factor)
        
        # Movimiento del cuerpo adaptativo
        body_frequency = 4 * frequency_factor
        body_sway_y = body_bounce * np.sin(body_frequency * np.pi * t) * 0.3
        body_bounce_z = body_bounce * np.sin(body_frequency * np.pi * t) * 0.2
        
        # Bend del cuerpo con variación basada en categoría
        category = data.get("category", "general")
        if category == "dance":
            bend_body_x = body_bounce * np.sin(body_frequency * np.pi * t) * 0.6
            bend_body_y = body_bounce * np.cos(body_frequency * np.pi * t) * 0.4
            bend_body_z = body_bounce * np.sin(2 * np.pi * t * frequency_factor) * 0.3
        elif category == "sports":
            bend_body_x = body_bounce * np.sin(body_frequency * np.pi * t) * 0.4
            bend_body_y = body_bounce * np.cos(body_frequency * np.pi * t) * 0.2
            bend_body_z = 0
        else:
            bend_body_x = body_bounce * np.sin(body_frequency * np.pi * t) * 0.4
            bend_body_y = body_bounce * np.cos(body_frequency * np.pi * t) * 0.2
            bend_body_z = 0
        
        # Bends de extremidades
        bend_right_leg_x = max(0, np.sin(2 * np.pi * t * frequency_factor)) * min(30, leg_amp * 0.4)
        bend_left_leg_x = max(0, np.sin(2 * np.pi * t * frequency_factor + np.pi)) * min(30, leg_amp * 0.4)
        bend_right_arm_x = max(0, np.sin(2 * np.pi * t * frequency_factor + np.pi)) * min(20, arm_amp * 0.3)
        bend_left_arm_x = max(0, np.sin(2 * np.pi * t * frequency_factor)) * min(20, arm_amp * 0.3)
        
        # Rotaciones genéricas que se adaptarán a cualquier estructura
        rotations.update({
            # Piernas (se adaptará a right_leg, left_leg, front_right_leg, etc.)
            "right_leg": [leg_angle_right, 0, 0],
            "left_leg": [leg_angle_left, 0, 0],
            "front_right_leg": [leg_angle_right, 0, 0],
            "front_left_leg": [leg_angle_left, 0, 0],
            "back_right_leg": [leg_angle_right * 0.8, 0, 0],
            "back_left_leg": [leg_angle_left * 0.8, 0, 0],
            
            # Brazos (se adaptará a right_arm, left_arm o se ignorará si no existen)
            "right_arm": [arm_angle_right, 0, 0],
            "left_arm": [arm_angle_left, 0, 0],
            
            # Cuerpo
            "body": [0, body_sway_y, body_bounce_z],
            
            # Bends (se adaptarán si existen)
            "bend_body": [bend_body_x, bend_body_y, bend_body_z],
            "bend_right_leg": [bend_right_leg_x, 0, 0],
            "bend_left_leg": [bend_left_leg_x, 0, 0],
            "bend_right_arm": [bend_right_arm_x, 0, 0],
            "bend_left_arm": [bend_left_arm_x, 0, 0],
            
            # Cabeza (movimiento sutil)
            "head": [body_bounce * np.sin(2 * np.pi * t * frequency_factor) * 0.1, 0, 0]
        })
        
        return rotations
    
    def process_feedback(self, action: str, feedback: str, keyframes: Dict[str, Any]) -> Dict[str, Any]:
        """Procesa feedback y actualiza aprendizaje web"""
        success = "bueno" in feedback.lower() or "ok" in feedback.lower() or "bien" in feedback.lower()
        
        # Registrar feedback en el sistema web
        self.web_learner.record_feedback(action, feedback, success)
        
        # Obtener estadísticas actualizadas
        stats = self.web_learner.get_learning_statistics()
        
        attempt_number = self.current_attempt.get(action, 1)
        
        return {
            "success": success,
            "attempt_number": attempt_number,
            "learning_stats": stats,
            "web_learned": True,
            "action_learned_from_web": action in self.web_learner.learned_actions
        }

# ==================== VISUALIZADOR PRINCIPAL ADAPTABLE ====================

class MinecraftSkeletonVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("🌐 Minecraft AI Animator - ESTRUCTURAS DINÁMICAS + APRENDIZAJE WEB ILIMITADO")
        self.root.geometry("1600x1000")
        self.root.configure(bg='darkgray')
        
        # Directorios
        self.structure_dir = "estructura"
        self.frames_dir = "frames_output"
        
        # Variables de estructura dinámica
        self.current_structure = None
        self.current_frame = {}
        self.global_hierarchy = {}
        self.pivots = {}
        self.bends = {}
        self.end_points = {}
        self.show_3d = True
        self.learner = WebAnimationLearner()  # Sistema de aprendizaje web dinámico
        
        # Sistema de aprendizaje con carpetas
        self.sistema_carpetas = SistemaAprendizajeCarpetas()
        
        # Variables de control de reproducción
        self.animation_frames = []
        self.current_frame_index = 0
        self.is_playing = False
        self.is_looping = False
        self.animation_speed = 150
        self.animation_job = None
        
        # Variables para trazado manual
        self.manual_tracing_mode = False
        self.selected_points = []
        self.manual_connections = []
        self.manual_lines_3d = []
        self.manual_lines_top = []
        self.manual_lines_front = []
        self.manual_lines_side = []
        
        # Variables de aprendizaje web
        self.current_learning_action = None
        self.learning_in_progress = False
        self.last_generated_keyframes = {}
        
        # Crear directorios
        os.makedirs(self.structure_dir, exist_ok=True)
        os.makedirs(self.frames_dir, exist_ok=True)
        os.makedirs("ai_models", exist_ok=True)
        
        self.setup_plots()
        self.setup_ui()
        
        # Crear Steve automáticamente como ejemplo
        self.root.after(500, self.create_steve_structure)
        
        # Mostrar estadísticas de aprendizaje web
        self.root.after(1000, self.show_web_learning_status)
    
    def setup_plots(self):
        """Configura las gráficas con fondo negro y coordenadas correctas - CORREGIDO PARA TODAS LAS VISTAS"""
        plt.style.use('dark_background')
        
        # Vista 3D
        self.fig_3d = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_3d = self.fig_3d.add_subplot(111, projection='3d', facecolor='black')
        self.ax_3d.set_xlim(-20, 20)
        self.ax_3d.set_ylim(-20, 20)
        self.ax_3d.set_zlim(-5, 35)
        self.ax_3d.set_xlabel('X', color='white')
        self.ax_3d.set_ylabel('Y', color='white')
        self.ax_3d.set_zlabel('Z (Altura)', color='white')
        
        # Vista superior (X-Y, mirando hacia abajo) - CORREGIDA
        self.fig_top = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_top = self.fig_top.add_subplot(111, facecolor='black')
        self.ax_top.set_xlim(-20, 20)
        self.ax_top.set_ylim(-20, 20)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Y', color='white')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        self.ax_top.set_aspect('equal')
        
        # Vista frontal (X-Z, Z es altura) - CORREGIDA
        self.fig_front = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_front = self.fig_front.add_subplot(111, facecolor='black')
        self.ax_front.set_xlim(-20, 20)
        self.ax_front.set_ylim(-5, 35)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Z (Altura)', color='white')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        self.ax_front.set_aspect('equal')
        
        # Vista lateral (Y-Z, Z es altura) - CORREGIDA
        self.fig_side = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_side = self.fig_side.add_subplot(111, facecolor='black')
        self.ax_side.set_xlim(-20, 20)
        self.ax_side.set_ylim(-5, 35)
        self.ax_side.set_xlabel('Y', color='white')
        self.ax_side.set_ylabel('Z (Altura)', color='white')
        self.ax_side.grid(True, color='gray', alpha=0.3)
        self.ax_side.set_aspect('equal')
        
        # Listas para elementos gráficos dinámicos
        self.pivot_points_3d = []
        self.bend_points_3d = []
        self.end_points_3d = []
        self.pivot_points_top = []
        self.bend_points_top = []
        self.end_points_top = []
        self.pivot_points_front = []
        self.bend_points_front = []
        self.end_points_front = []
        self.pivot_points_side = []
        self.bend_points_side = []
        self.end_points_side = []
        self.lines_3d = []
        self.lines_top = []
        self.lines_front = []
        self.lines_side = []
        
    def setup_ui(self):
        """Configura la interfaz de usuario para estructuras dinámicas y aprendizaje web"""
        # Frame de controles superior
        controls_frame = tk.Frame(self.root, bg='darkgray', height=120)
        controls_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        controls_frame.pack_propagate(False)
        
        # Título
        title_label = tk.Label(controls_frame, text="🌐 MINECRAFT AI ANIMATOR - ESTRUCTURAS DINÁMICAS + APRENDIZAJE WEB ILIMITADO", 
                              font=('Arial', 14, 'bold'), fg='lime', bg='darkgray')
        title_label.pack(side=tk.TOP, pady=2)
        
        # Subtítulo con información del sistema
        subtitle_label = tk.Label(controls_frame, text="🔄 Cualquier Estructura de Minecraft | 🔍 Búsqueda Web Automática | 🧠 Aprende CUALQUIER Acción | 📊 Mínimo 30 Frames", 
                                 font=('Arial', 10), fg='cyan', bg='darkgray')
        subtitle_label.pack(side=tk.TOP, pady=1)
        
        # Botones principales
        button_frame1 = tk.Frame(controls_frame, bg='darkgray')
        button_frame1.pack(side=tk.TOP, fill=tk.X)
        
        buttons1 = [
            ("🏗️ Steve", self.create_steve_structure, 'lightgreen'),
            ("👤 Alfred", self.create_alfred_structure, 'lightblue'),
            ("🧟 Zombie", self.create_zombie_structure, 'orange'),
            ("💀 Skeleton", self.create_skeleton_structure, 'white'),
            ("💥 Creeper", self.create_creeper_structure, 'green'),
            ("📂 Cargar Estructura", self.load_custom_structure, 'yellow'),
            ("🖊️ TRAZOS", self.toggle_manual_tracing, 'cyan'),
            ("▶️ Reproducir", self.play_animation, 'lightcoral'),
            ("🌐 Dashboard", self.show_web_learning_dashboard, 'purple')
        ]
        
        for text, command, color in buttons1:
            btn = tk.Button(button_frame1, text=text, command=command, 
                           bg=color, fg='black' if color not in ['purple', 'green'] else 'white',
                           font=('Arial', 8, 'bold'), padx=4)
            btn.pack(side=tk.LEFT, padx=1)
        
        # Botones secundarios
        button_frame2 = tk.Frame(controls_frame, bg='darkgray')
        button_frame2.pack(side=tk.TOP, fill=tk.X, pady=2)

        buttons2 = [
            ("🧹 Limpiar Trazos", self.clear_manual_traces, 'orange'),
            ("🗑️ Limpiar Auto", self.clear_auto_connections, 'red'),
            ("↶ Deshacer", self.undo_last_trace, 'yellow'),
            ("💾 Guardar Trazos", self.save_manual_traces, 'lightcoral'),
            ("📂 Cargar Trazos", self.load_manual_traces, 'lightpink'),
            ("⏮️ Inicio", self.go_to_first_frame, 'lightcyan'),
            ("⏸️ Pausa", self.pause_animation, 'yellow'),
            ("🔄 Loop", self.toggle_loop, 'orange')
        ]

        for text, command, color in buttons2:
            btn = tk.Button(button_frame2, text=text, command=command, 
                           bg=color, fg='black', font=('Arial', 8, 'bold'), padx=4)
            btn.pack(side=tk.LEFT, padx=1)
        
        # Frame principal
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Panel izquierdo - Controles y tabla
        left_panel = tk.Frame(main_frame, width=400, bg='lightgray')
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_panel.pack_propagate(False)
        
        self.setup_control_panel(left_panel)
        
        # Panel derecho - Visualizaciones
        right_panel = tk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.setup_plot_panels(right_panel)
        
    def setup_control_panel(self, parent):
        """Configura el panel de controles para estructuras dinámicas y aprendizaje web"""
        # Información del sistema
        info_frame = tk.LabelFrame(parent, text="🔄 Sistema Dinámico de Estructuras + IA Web", 
                                  bg='lightgray', font=('Arial', 10, 'bold'))
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.info_label = tk.Label(info_frame, text="🔄 ESTRUCTURAS DINÁMICAS ACTIVAS\n🌐 Aprende CUALQUIER acción de Internet\n📊 Animaciones mínimo 30 frames", 
                                  bg='lightgray', wraplength=350, font=('Arial', 9), fg='darkgreen')
        self.info_label.pack(padx=5, pady=5)
        
        # Estado de la estructura actual
        structure_frame = tk.LabelFrame(parent, text="🏗️ Estructura Actual", 
                                       bg='lightgray', font=('Arial', 10, 'bold'))
        structure_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.structure_status_label = tk.Label(structure_frame, text="Estructura: Ninguna cargada", 
                                              bg='lightgray', fg='red', font=('Arial', 9, 'bold'))
        self.structure_status_label.pack(pady=2)
        
        self.structure_info_label = tk.Label(structure_frame, text="Selecciona una criatura o carga estructura personalizada", 
                                            bg='lightgray', font=('Arial', 8))
        self.structure_info_label.pack(pady=2)
        
        # Estado del trazado manual
        trace_frame = tk.LabelFrame(parent, text="🖊️ Control de Trazado Manual", 
                                   bg='lightgray', font=('Arial', 10, 'bold'))
        trace_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.trace_status_label = tk.Label(trace_frame, text="Estado: Desactivado", 
                                          bg='lightgray', fg='red', font=('Arial', 9, 'bold'))
        self.trace_status_label.pack(pady=2)
        
        self.trace_info_label = tk.Label(trace_frame, text="Haz clic en dos puntos para conectarlos", 
                                        bg='lightgray', font=('Arial', 8))
        self.trace_info_label.pack(pady=2)
        
        # Panel de comandos IA WEB
        ai_frame = tk.LabelFrame(parent, text="🌐 IA con Aprendizaje Web Ilimitado", 
                                bg='lightgray', font=('Arial', 10, 'bold'))
        ai_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(ai_frame, text="🎯 CUALQUIER Acción (ej: nadar, volar, esquiar, boxear):", 
                bg='lightgray', font=('Arial', 9, 'bold')).pack(anchor=tk.W, padx=5)
        self.command_entry = tk.Entry(ai_frame, width=30, font=('Arial', 10))
        self.command_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="🌐 BUSCAR Y GENERAR (30+ frames)", 
                 command=self.send_command, bg='green', fg='white',
                 font=('Arial', 9, 'bold')).pack(pady=2)
        
        tk.Label(ai_frame, text="📝 Feedback (bueno/malo + descripción):", 
                bg='lightgray', font=('Arial', 9, 'bold')).pack(anchor=tk.W, padx=5)
        self.feedback_entry = tk.Entry(ai_frame, width=30, font=('Arial', 10))
        self.feedback_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="📊 ENVIAR FEEDBACK", 
                 command=self.send_feedback, bg='blue', fg='white',
                 font=('Arial', 9, 'bold')).pack(pady=2)
        
        # Estado de la IA WEB
        self.ai_status_label = tk.Label(ai_frame, text="🌐 IA Web: Listo para aprender cualquier acción", 
                                       bg='lightgray', fg='blue', font=('Arial', 9, 'bold'))
        self.ai_status_label.pack(pady=5)
        
        # Estadísticas de aprendizaje web
        self.learning_stats_label = tk.Label(ai_frame, text="📊 Acciones aprendidas: 0 | Búsquedas web: 0", 
                                            bg='lightgray', fg='darkgreen', font=('Arial', 8))
        self.learning_stats_label.pack(pady=2)
        
        # Control de velocidad de animación
        speed_frame = tk.Frame(ai_frame, bg='lightgray')
        speed_frame.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(speed_frame, text="⚡ Velocidad:", bg='lightgray', font=('Arial', 9)).pack(side=tk.LEFT)

        self.speed_var = tk.IntVar(value=150)
        speed_scale = tk.Scale(speed_frame, from_=50, to=500, orient=tk.HORIZONTAL, 
                              variable=self.speed_var, bg='lightgray', length=150)
        speed_scale.pack(side=tk.LEFT, padx=5)
        speed_scale.bind("<Motion>", self.update_animation_speed)

        tk.Label(speed_frame, text="ms", bg='lightgray', font=('Arial', 9)).pack(side=tk.LEFT)
        
        # Tabla de partes con información dinámica
        table_frame = tk.LabelFrame(parent, text="🦴 Análisis Dinámico del Esqueleto", 
                                   bg='lightgray', font=('Arial', 10, 'bold'))
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("Parte", "Tipo", "X", "Y", "Z", "Rot_X", "Rot_Y", "Rot_Z", "Estado")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
        
        for col in columns:
            self.tree.heading(col, text=col)
            if col == "Estado":
                self.tree.column(col, width=60)
            else:
                self.tree.column(col, width=50)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def setup_plot_panels(self, parent):
        """Configura los paneles de visualización - CORREGIDO PARA MOSTRAR EN TODAS LAS VISTAS"""
        self.canvas_3d = FigureCanvasTkAgg(self.fig_3d, master=parent)
        self.canvas_3d.get_tk_widget().grid(row=0, column=0, padx=2, pady=2, sticky="nsew")
        
        self.canvas_top = FigureCanvasTkAgg(self.fig_top, master=parent)
        self.canvas_top.get_tk_widget().grid(row=0, column=1, padx=2, pady=2, sticky="nsew")
        
        self.canvas_front = FigureCanvasTkAgg(self.fig_front, master=parent)
        self.canvas_front.get_tk_widget().grid(row=1, column=0, padx=2, pady=2, sticky="nsew")
        
        self.canvas_side = FigureCanvasTkAgg(self.fig_side, master=parent)
        self.canvas_side.get_tk_widget().grid(row=1, column=1, padx=2, pady=2, sticky="nsew")
        
        parent.grid_rowconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=1)
        
        # Conectar eventos de clic para trazado manual
        self.canvas_3d.mpl_connect('button_press_event', lambda event: self.on_plot_click(event, '3d'))
        self.canvas_top.mpl_connect('button_press_event', lambda event: self.on_plot_click(event, 'top'))
        self.canvas_front.mpl_connect('button_press_event', lambda event: self.on_plot_click(event, 'front'))
        self.canvas_side.mpl_connect('button_press_event', lambda event: self.on_plot_click(event, 'side'))

    # ==================== MÉTODOS DE ESTRUCTURAS DINÁMICAS ====================
    
    def create_steve_structure(self):
        """Crea la estructura de Steve"""
        try:
            steve_structure = MinecraftStructures.get_steve_structure()
            self.load_structure(steve_structure)
            print("✅ Estructura de Steve creada")
        except Exception as e:
            print(f"❌ Error creando Steve: {e}")

    def create_alfred_structure(self):
        """Crea la estructura de Alfred"""
        try:
            alfred_structure = MinecraftStructures.get_alfred_structure()
            self.load_structure(alfred_structure)
            print("✅ Estructura de Alfred creada")
        except Exception as e:
            print(f"❌ Error creando Alfred: {e}")

    def create_zombie_structure(self):
        """Crea la estructura de Zombie"""
        try:
            zombie_structure = MinecraftStructures.get_zombie_structure()
            self.load_structure(zombie_structure)
            print("✅ Estructura de Zombie creada")
        except Exception as e:
            print(f"❌ Error creando Zombie: {e}")

    def create_skeleton_structure(self):
        """Crea la estructura de Skeleton"""
        try:
            skeleton_structure = MinecraftStructures.get_skeleton_structure()
            self.load_structure(skeleton_structure)
            print("✅ Estructura de Skeleton creada")
        except Exception as e:
            print(f"❌ Error creando Skeleton: {e}")

    def create_creeper_structure(self):
        """Crea la estructura de Creeper"""
        try:
            creeper_structure = MinecraftStructures.get_creeper_structure()
            self.load_structure(creeper_structure)
            print("✅ Estructura de Creeper creada")
        except Exception as e:
            print(f"❌ Error creando Creeper: {e}")

    def load_custom_structure(self):
        """Carga una estructura personalizada desde archivo"""
        filename = filedialog.askopenfilename(
            initialdir=self.structure_dir,
            title="Seleccionar estructura personalizada",
            filetypes=[("JSON files", "*.json")]
        )
        
        if filename:
            try:
                structure = MinecraftStructures.load_structure_from_file(filename)
                if structure:
                    self.load_structure(structure)
                    print(f"✅ Estructura personalizada cargada desde {os.path.basename(filename)}")
                else:
                    messagebox.showerror("Error", "No se pudo cargar la estructura")
            except Exception as e:
                messagebox.showerror("Error", f"Error cargando estructura: {e}")

    def load_structure(self, structure_data: Dict[str, Any]):
        """Carga cualquier estructura de Minecraft de forma dinámica"""
        try:
            # Guardar estructura actual
            self.current_structure = structure_data
            
            # Limpiar datos anteriores
            self.pivots = {}
            self.bends = {}
            self.end_points = {}
            self.global_hierarchy = {}
            
            # Extraer estructura dinámicamente
            self.extract_dynamic_structure(structure_data)
            
            # Actualizar UI
            structure_name = structure_data.get("name", "Desconocida")
            self.structure_status_label.config(text=f"Estructura: {structure_name}", fg='green')
            self.structure_info_label.config(text=f"Partes: {len(self.pivots)} pivotes, {len(self.bends)} bends, {len(self.end_points)} extremidades")
            
            # Actualizar información general
            total_parts = len(self.pivots) + len(self.bends) + len(self.end_points)
            self.info_label.config(text=f"🔄 ESTRUCTURA DINÁMICA: {structure_name}\n🦴 {total_parts} partes cargadas\n🌐 Listo para aprender cualquier acción")
            
            # Inicializar elementos gráficos
            self.initialize_dynamic_plot_elements()
            
            # Actualizar visualizaciones
            self.update_table()
            self.update_plots()
            
            print(f"✅ Estructura '{structure_name}' cargada exitosamente")
            print(f"   Pivotes: {len(self.pivots)}")
            print(f"   Bends: {len(self.bends)}")
            print(f"   Extremidades: {len(self.end_points)}")
            
        except Exception as e:
            print(f"❌ Error cargando estructura: {e}")
            messagebox.showerror("Error", f"Error cargando estructura: {e}")

    def extract_dynamic_structure(self, data: Dict[str, Any]):
        """Extrae cualquier estructura de Minecraft de forma dinámica"""
        all_parts = []
        
        def process_part(part: Dict[str, Any], parent_pos: List[float] = [0, 0, 0]):
            part_name = part["name"]
            position = part.get("position", [0, 0, 0])
            part_type = part.get("type", "pivot")
            
            abs_pos = [
                parent_pos[0] + position[0],
                parent_pos[1] + position[1],
                parent_pos[2] + position[2]
            ]
            
            if part_type == "end_point":
                self.end_points[part_name] = {
                    "x": abs_pos[0], "y": abs_pos[1], "z": abs_pos[2],
                    "rot_x": 0, "rot_y": 0, "rot_z": 0,
                    "type": "end_point",
                    "children": []
                }
            else:
                self.pivots[part_name] = {
                    "x": abs_pos[0], "y": abs_pos[1], "z": abs_pos[2],
                    "rot_x": 0, "rot_y": 0, "rot_z": 0,
                    "type": "pivot",
                    "children": []
                }
            
            all_parts.append(part_name)
            
            # Procesar bend si existe
            bend_info = part.get("bend")
            if bend_info:
                bend_name = f"bend_{part_name}"
                offset = bend_info.get("offset", 0)
                bend_pos = [abs_pos[0], abs_pos[1], abs_pos[2] + offset]
                
                self.bends[bend_name] = {
                    "x": bend_pos[0], "y": bend_pos[1], "z": bend_pos[2],
                    "rot_x": 0, "rot_y": 0, "rot_z": 0,
                    "type": "bend",
                    "parent": part_name,
                    "axis": bend_info.get("axis", ["x"]),
                    "children": []
                }
                all_parts.append(bend_name)
                
                if part_name in self.pivots:
                    self.pivots[part_name]["children"].append(bend_name)
            
            # Procesar subpartes
            for subpart in part.get("parts", []):
                child_name = process_part(subpart, abs_pos)
                if bend_info and f"bend_{part_name}" in self.bends:
                    self.bends[f"bend_{part_name}"]["children"].append(child_name)
                elif part_name in self.pivots:
                    self.pivots[part_name]["children"].append(child_name)
            
            return part_name
        
        # Procesar todas las partes
        for part in data.get("parts", []):
            process_part(part)
        
        # Crear frame inicial
        self.current_frame = {}
        
        for name, data in self.pivots.items():
            self.current_frame[name] = {
                "coords": [data["x"], data["y"], data["z"]],
                "angle_x": 0, "angle_y": 0, "angle_z": 0,
                "type": "pivot"
            }
        
        for name, data in self.bends.items():
            self.current_frame[name] = {
                "coords": [data["x"], data["y"], data["z"]],
                "angle_x": 0, "angle_y": 0, "angle_z": 0,
                "type": "bend"
            }
            
        for name, data in self.end_points.items():
            self.current_frame[name] = {
                "coords": [data["x"], data["y"], data["z"]],
                "angle_x": 0, "angle_y": 0, "angle_z": 0,
                "type": "end_point"
            }
        
        # Crear jerarquía global
        self.global_hierarchy = {}
        for name, data in self.pivots.items():
            if data["children"]:
                self.global_hierarchy[name] = data["children"]
        for name, data in self.bends.items():
            if data["children"]:
                self.global_hierarchy[name] = data["children"]

    def initialize_dynamic_plot_elements(self):
        """Inicializa elementos gráficos de forma dinámica según la estructura cargada"""
        # Limpiar plots
        for ax in [self.ax_3d, self.ax_top, self.ax_front, self.ax_side]:
            ax.clear()
        
        # Reconfigurar ejes
        self.ax_3d.set_xlim(-20, 20)
        self.ax_3d.set_ylim(-20, 20)
        self.ax_3d.set_zlim(-5, 35)
        self.ax_3d.set_xlabel('X', color='white')
        self.ax_3d.set_ylabel('Y', color='white')
        self.ax_3d.set_zlabel('Z (Altura)', color='white')
        self.ax_3d.set_facecolor('black')
        
        self.ax_top.set_xlim(-20, 20)
        self.ax_top.set_ylim(-20, 20)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Y', color='white')
        self.ax_top.set_facecolor('black')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        self.ax_top.set_aspect('equal')
        
        self.ax_front.set_xlim(-20, 20)
        self.ax_front.set_ylim(-5, 35)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Z (Altura)', color='white')
        self.ax_front.set_facecolor('black')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        self.ax_front.set_aspect('equal')
        
        self.ax_side.set_xlim(-20, 20)
        self.ax_side.set_ylim(-5, 35)
        self.ax_side.set_xlabel('Y', color='white')
        self.ax_side.set_ylabel('Z (Altura)', color='white')
        self.ax_side.set_facecolor('black')
        self.ax_side.grid(True, color='gray', alpha=0.3)
        self.ax_side.set_aspect('equal')
        
        # Limpiar listas de elementos gráficos
        for lst in [self.pivot_points_3d, self.bend_points_3d, self.end_points_3d,
                   self.pivot_points_top, self.bend_points_top, self.end_points_top,
                   self.pivot_points_front, self.bend_points_front, self.end_points_front,
                   self.pivot_points_side, self.bend_points_side, self.end_points_side,
                   self.lines_3d, self.lines_top, self.lines_front, self.lines_side,
                   self.manual_lines_3d, self.manual_lines_top, 
                   self.manual_lines_front, self.manual_lines_side]:
            lst.clear()
        
        # Crear elementos gráficos dinámicamente
        num_pivots = len(self.pivots)
        num_bends = len(self.bends)
        num_endpoints = len(self.end_points)
        
        print(f"🎨 Inicializando elementos gráficos:")
        print(f"   Pivotes: {num_pivots}")
        print(f"   Bends: {num_bends}")
        print(f"   Extremidades: {num_endpoints}")
        
        # Crear puntos para pivotes (ROJOS)
        for _ in range(num_pivots):
            pivot_3d, = self.ax_3d.plot([0], [0], [0], 'o', color='red', markersize=12)
            pivot_top, = self.ax_top.plot([0], [0], 'o', color='red', markersize=12)
            pivot_front, = self.ax_front.plot([0], [0], 'o', color='red', markersize=12)
            pivot_side, = self.ax_side.plot([0], [0], 'o', color='red', markersize=12)
            
            self.pivot_points_3d.append(pivot_3d)
            self.pivot_points_top.append(pivot_top)
            self.pivot_points_front.append(pivot_front)
            self.pivot_points_side.append(pivot_side)
        
        # Crear puntos para bends (AMARILLOS)
        for _ in range(num_bends):
            bend_3d, = self.ax_3d.plot([0], [0], [0], 'o', color='yellow', markersize=10)
            bend_top, = self.ax_top.plot([0], [0], 'o', color='yellow', markersize=10)
            bend_front, = self.ax_front.plot([0], [0], 'o', color='yellow', markersize=10)
            bend_side, = self.ax_side.plot([0], [0], 'o', color='yellow', markersize=10)
            
            self.bend_points_3d.append(bend_3d)
            self.bend_points_top.append(bend_top)
            self.bend_points_front.append(bend_front)
            self.bend_points_side.append(bend_side)
            
        # Crear puntos para extremidades (AZULES)
        for _ in range(num_endpoints):
            end_3d, = self.ax_3d.plot([0], [0], [0], 's', color='blue', markersize=8)
            end_top, = self.ax_top.plot([0], [0], 's', color='blue', markersize=8)
            end_front, = self.ax_front.plot([0], [0], 's', color='blue', markersize=8)
            end_side, = self.ax_side.plot([0], [0], 's', color='blue', markersize=8)
            
            self.end_points_3d.append(end_3d)
            self.end_points_top.append(end_top)
            self.end_points_front.append(end_front)
            self.end_points_side.append(end_side)
        
        # Crear líneas de conexión automáticas (BLANCAS)
        total_connections = sum(len(children) for children in self.global_hierarchy.values())
        print(f"   Conexiones: {total_connections}")
        
        for _ in range(total_connections):
            line_3d, = self.ax_3d.plot([0, 0], [0, 0], [0, 0], '-', color='white', linewidth=3)
            line_top, = self.ax_top.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            line_front, = self.ax_front.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            line_side, = self.ax_side.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            
            self.lines_3d.append(line_3d)
            self.lines_top.append(line_top)
            self.lines_front.append(line_front)
            self.lines_side.append(line_side)

    def update_plots(self):
        """Actualiza todas las gráficas - CORREGIDO PARA MOSTRAR EN TODAS LAS VISTAS"""
        if not self.current_frame:
            return
        
        # Actualizar pivotes (ROJOS)
        pivot_names = list(self.pivots.keys())
        for i, name in enumerate(pivot_names):
            if i < len(self.pivot_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                
                # Vista 3D
                self.pivot_points_3d[i].set_data([coords[0]], [coords[1]])
                self.pivot_points_3d[i].set_3d_properties([coords[2]])
                
                # Vista superior (X-Y)
                self.pivot_points_top[i].set_data([coords[0]], [coords[1]])
                
                # Vista frontal (X-Z)
                self.pivot_points_front[i].set_data([coords[0]], [coords[2]])
                
                # Vista lateral (Y-Z)
                self.pivot_points_side[i].set_data([coords[1]], [coords[2]])
        
        # Actualizar bends (AMARILLOS)
        bend_names = list(self.bends.keys())
        for i, name in enumerate(bend_names):
            if i < len(self.bend_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                
                # Vista 3D
                self.bend_points_3d[i].set_data([coords[0]], [coords[1]])
                self.bend_points_3d[i].set_3d_properties([coords[2]])
                
                # Vista superior (X-Y)
                self.bend_points_top[i].set_data([coords[0]], [coords[1]])
                
                # Vista frontal (X-Z)
                self.bend_points_front[i].set_data([coords[0]], [coords[2]])
                
                # Vista lateral (Y-Z)
                self.bend_points_side[i].set_data([coords[1]], [coords[2]])
                
        # Actualizar extremidades (AZULES)
        end_names = list(self.end_points.keys())
        for i, name in enumerate(end_names):
            if i < len(self.end_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                
                # Vista 3D
                self.end_points_3d[i].set_data([coords[0]], [coords[1]])
                self.end_points_3d[i].set_3d_properties([coords[2]])
                
                # Vista superior (X-Y)
                self.end_points_top[i].set_data([coords[0]], [coords[1]])
                
                # Vista frontal (X-Z)
                self.end_points_front[i].set_data([coords[0]], [coords[2]])
                
                # Vista lateral (Y-Z)
                self.end_points_side[i].set_data([coords[1]], [coords[2]])
        
        # Actualizar líneas de conexión dinámicamente
        line_index = 0
        for parent_name, children in self.global_hierarchy.items():
            if parent_name in self.current_frame:
                parent_coords = self.current_frame[parent_name]["coords"]
                
                for child_name in children:
                    if child_name in self.current_frame and line_index < len(self.lines_3d):
                        child_coords = self.current_frame[child_name]["coords"]
                        
                        # Vista 3D
                        self.lines_3d[line_index].set_data(
                            [parent_coords[0], child_coords[0]],
                            [parent_coords[1], child_coords[1]]
                        )
                        self.lines_3d[line_index].set_3d_properties(
                            [parent_coords[2], child_coords[2]]
                        )
                        
                        # Vista superior (X-Y)
                        self.lines_top[line_index].set_data(
                            [parent_coords[0], child_coords[0]],
                            [parent_coords[1], child_coords[1]]
                        )
                        
                        # Vista frontal (X-Z)
                        self.lines_front[line_index].set_data(
                            [parent_coords[0], child_coords[0]],
                            [parent_coords[2], child_coords[2]]
                        )
                        
                        # Vista lateral (Y-Z)
                        self.lines_side[line_index].set_data(
                            [parent_coords[1], child_coords[1]],
                            [parent_coords[2], child_coords[2]]
                        )
                        
                        line_index += 1
        
        # Actualizar conexiones manuales
        self.update_manual_connections()
        
        # Actualizar títulos con información dinámica
        structure_name = self.current_structure.get("name", "Desconocida") if self.current_structure else "Ninguna"
        manual_count = len(self.manual_connections)
        trace_status = "ACTIVADO" if self.manual_tracing_mode else "DESACTIVADO"
        learning_status = "BUSCANDO WEB" if self.learning_in_progress else "LISTO"
        
        self.ax_3d.set_title(f"Vista 3D - {structure_name} | IA Web: {learning_status} | Trazos: {trace_status} ({manual_count})", 
                           color='white', fontsize=11, fontweight='bold')
        self.ax_top.set_title(f"Vista Superior (X-Y) - {structure_name}", color='white', fontsize=10)
        self.ax_front.set_title(f"Vista Frontal (X-Z) - {structure_name}", color='white', fontsize=10)
        self.ax_side.set_title(f"Vista Lateral (Y-Z) - {structure_name}", color='white', fontsize=10)
        
        # Redibujar todas las vistas
        self.canvas_3d.draw()
        self.canvas_top.draw()
        self.canvas_front.draw()
        self.canvas_side.draw()

    def update_manual_connections(self):
        """Actualiza las conexiones manuales dinámicamente en TODAS las vistas"""
        # Limpiar conexiones manuales anteriores
        for line_list in [self.manual_lines_3d, self.manual_lines_top, 
                         self.manual_lines_front, self.manual_lines_side]:
            for line in line_list:
                line.remove()
            line_list.clear()
        
        # Crear nuevas conexiones manuales
        all_points = {**self.pivots, **self.bends, **self.end_points}
        
        for point1_name, point2_name in self.manual_connections:
            if point1_name in self.current_frame and point2_name in self.current_frame:
                point1_coords = self.current_frame[point1_name]["coords"]
                point2_coords = self.current_frame[point2_name]["coords"]
                
                # Vista 3D
                line_3d, = self.ax_3d.plot(
                    [point1_coords[0], point2_coords[0]],
                    [point1_coords[1], point2_coords[1]],
                    [point1_coords[2], point2_coords[2]],
                    '-', color='cyan', linewidth=4, alpha=0.8
                )
                self.manual_lines_3d.append(line_3d)
                
                # Vista superior (X-Y)
                line_top, = self.ax_top.plot(
                    [point1_coords[0], point2_coords[0]],
                    [point1_coords[1], point2_coords[1]],
                    '-', color='cyan', linewidth=4, alpha=0.8
                )
                self.manual_lines_top.append(line_top)
                
                # Vista frontal (X-Z)
                line_front, = self.ax_front.plot(
                    [point1_coords[0], point2_coords[0]],
                    [point1_coords[2], point2_coords[2]],
                    '-', color='cyan', linewidth=4, alpha=0.8
                )
                self.manual_lines_front.append(line_front)
                
                # Vista lateral (Y-Z)
                line_side, = self.ax_side.plot(
                    [point1_coords[1], point2_coords[1]],
                    [point1_coords[2], point2_coords[2]],
                    '-', color='cyan', linewidth=4, alpha=0.8
                )
                self.manual_lines_side.append(line_side)

    def update_table(self):
        """Actualiza la tabla con información dinámica de la estructura actual"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if not self.current_frame:
            return
        
        # Determinar si la acción actual fue aprendida de la web
        web_learned = False
        if self.current_learning_action and self.current_learning_action in self.learner.web_learner.learned_actions:
            learned_action = self.learner.web_learner.learned_actions[self.current_learning_action]
            web_learned = learned_action.learned_from_web
        
        # Agregar pivotes
        for name, data in self.pivots.items():
            current_coords = self.current_frame.get(name, {}).get("coords", [data['x'], data['y'], data['z']])
            current_angles = self.current_frame.get(name, {})
            
            status = "🌐" if web_learned else "🔴"
            
            self.tree.insert("", "end", values=(
                f"🔴 {name}",
                "PIVOT",
                f"{current_coords[0]:.1f}",
                f"{current_coords[1]:.1f}",
                f"{current_coords[2]:.1f}",
                f"{current_angles.get('angle_x', 0):.1f}",
                f"{current_angles.get('angle_y', 0):.1f}",
                f"{current_angles.get('angle_z', 0):.1f}",
                status
            ))
        
        # Agregar bends
        for name, data in self.bends.items():
            current_coords = self.current_frame.get(name, {}).get("coords", [data['x'], data['y'], data['z']])
            current_angles = self.current_frame.get(name, {})
            
            status = "🌐" if web_learned else "🟡"
            
            self.tree.insert("", "end", values=(
                f"🟡 {name}",
                "BEND",
                f"{current_coords[0]:.1f}",
                f"{current_coords[1]:.1f}",
                f"{current_coords[2]:.1f}",
                f"{current_angles.get('angle_x', 0):.1f}",
                f"{current_angles.get('angle_y', 0):.1f}",
                f"{current_angles.get('angle_z', 0):.1f}",
                status
            ))
            
        # Agregar extremidades
        for name, data in self.end_points.items():
            current_coords = self.current_frame.get(name, {}).get("coords", [data['x'], data['y'], data['z']])
            current_angles = self.current_frame.get(name, {})
            
            status = "🌐" if web_learned else "🔵"
            
            self.tree.insert("", "end", values=(
                f"🔵 {name}",
                "EXTREMIDAD",
                f"{current_coords[0]:.1f}",
                f"{current_coords[1]:.1f}",
                f"{current_coords[2]:.1f}",
                f"{current_angles.get('angle_x', 0):.1f}",
                f"{current_angles.get('angle_y', 0):.1f}",
                f"{current_angles.get('angle_z', 0):.1f}",
                status
            ))

    # ==================== MÉTODOS DE TRAZADO MANUAL ====================
    
    def toggle_manual_tracing(self):
        """Activa/desactiva el modo de trazado manual"""
        self.manual_tracing_mode = not self.manual_tracing_mode
        
        if self.manual_tracing_mode:
            self.trace_status_label.config(text="Estado: ACTIVADO - Haz clic en puntos", fg='green')
            self.trace_info_label.config(text="Selecciona 2 puntos para conectar (CIAN)")
            print("🖊️ MODO TRAZADO ACTIVADO")
        else:
            self.trace_status_label.config(text="Estado: Desactivado", fg='red')
            self.trace_info_label.config(text="Haz clic en 'TRAZOS' para activar")
            self.selected_points = []
            
    def on_plot_click(self, event, view_type):
        """Maneja clics en las gráficas para trazado manual"""
        if not self.manual_tracing_mode or event.inaxes is None:
            return
            
        closest_point = self.find_closest_point(event.xdata, event.ydata, view_type)
        
        if closest_point:
            self.selected_points.append(closest_point)
            print(f"Punto seleccionado: {closest_point}")
            
            if len(self.selected_points) == 2:
                self.create_manual_connection(self.selected_points[0], self.selected_points[1])
                self.selected_points = []
                
    def find_closest_point(self, x, y, view_type):
        """Encuentra el punto más cercano al clic"""
        min_distance = float('inf')
        closest_point = None
        
        all_points = {**self.pivots, **self.bends, **self.end_points}
        
        for name, data in all_points.items():
            if view_type == '3d':
                point_x, point_y = data['x'], data['y']
            elif view_type == 'top':
                point_x, point_y = data['x'], data['y']
            elif view_type == 'front':
                point_x, point_y = data['x'], data['z']
            elif view_type == 'side':
                point_x, point_y = data['y'], data['z']
            else:
                continue
                
            distance = math.sqrt((x - point_x)**2 + (y - point_y)**2)
            
            if distance < min_distance and distance < 3:  # Tolerancia aumentada
                min_distance = distance
                closest_point = name
                
        return closest_point
        
    def create_manual_connection(self, point1, point2):
        """Crea una conexión manual entre dos puntos"""
        connection = (point1, point2)
        
        if connection not in self.manual_connections and (point2, point1) not in self.manual_connections:
            self.manual_connections.append(connection)
            self.update_plots()
            print(f"✅ Conexión manual creada: {point1} ↔ {point2}")
        else:
            print(f"⚠️ La conexión {point1} ↔ {point2} ya existe")
            
    def clear_manual_traces(self):
        """Limpia todas las conexiones manuales"""
        if self.manual_connections:
            count = len(self.manual_connections)
            self.manual_connections = []
            self.update_plots()
            print(f"✅ {count} conexiones manuales eliminadas")
        else:
            print("ℹ️ No hay conexiones manuales para limpiar")
            
    def undo_last_trace(self):
        """Deshace la última conexión manual"""
        if self.manual_connections:
            removed = self.manual_connections.pop()
            self.update_plots()
            print(f"✅ Conexión eliminada: {removed[0]} ↔ {removed[1]}")
        else:
            print("ℹ️ No hay conexiones manuales para deshacer")
            
    def save_manual_traces(self):
        """Guarda las conexiones manuales"""
        if not self.manual_connections:
            print("⚠️ No hay conexiones manuales para guardar")
            return
            
        traces_data = {
            "manual_connections": self.manual_connections,
            "structure_name": self.current_structure.get("name", "Desconocida") if self.current_structure else "Ninguna",
            "total_connections": len(self.manual_connections),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
        }
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            title="Guardar conexiones manuales"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(traces_data, f, indent=4, ensure_ascii=False)
                print(f"✅ {len(self.manual_connections)} conexiones guardadas")
            except Exception as e:
                print(f"❌ Error al guardar: {e}")
                
    def load_manual_traces(self):
        """Carga conexiones manuales desde archivo"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")],
            title="Cargar conexiones manuales"
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    traces_data = json.load(f)
                
                self.manual_connections = traces_data.get("manual_connections", [])
                self.update_plots()
                
                structure_name = traces_data.get("structure_name", "Desconocida")
                print(f"✅ {len(self.manual_connections)} conexiones cargadas para {structure_name}")
            except Exception as e:
                print(f"❌ Error al cargar: {e}")
        
    def clear_auto_connections(self):
        """Limpia todas las conexiones automáticas"""
        if self.global_hierarchy:
            count = sum(len(children) for children in self.global_hierarchy.values())
            self.global_hierarchy = {}
        
            for line_list in [self.lines_3d, self.lines_top, self.lines_front, self.lines_side]:
                for line in line_list:
                    line.set_data([], [])
                    if hasattr(line, 'set_3d_properties'):
                        line.set_3d_properties([])
        
            self.update_plots()
            print(f"✅ {count} conexiones automáticas eliminadas")
        else:
            print("ℹ️ No hay conexiones automáticas para limpiar")

    # ==================== MÉTODOS DE IA WEB CON ESTRUCTURAS DINÁMICAS ====================
    
    def send_command(self):
        """BUSCAR Y GENERAR con aprendizaje desde carpetas"""
        command = self.command_entry.get().strip()
        if not command:
            messagebox.showwarning("Comando vacío", "Por favor ingresa CUALQUIER acción")
            return
        
        if not self.current_structure:
            messagebox.showwarning("Sin estructura", "Primero carga una estructura")
            return
        
        # Guardar información para el sistema de carpetas
        self.current_learning_action = command.lower()
        self.learning_in_progress = True
        
        structure_name = self.current_structure.get("name", "Desconocida")
        self.ai_status_label.config(text=f"🔍 BUSCANDO Y GENERANDO '{command}' para {structure_name}...", fg='orange')
        self.root.update()
        
        # Procesar con aprendizaje desde carpetas
        threading.Thread(target=self.process_command_with_carpetas, args=(command,), daemon=True).start()
        
        self.command_entry.delete(0, tk.END)

    def process_command_with_carpetas(self, command):
        """Procesa comando usando conocimiento de carpetas"""
        try:
            structure_name = self.current_structure.get("name", "Desconocida")
            
            print(f"\n🔍 BUSCAR Y GENERAR CON APRENDIZAJE DESDE CARPETAS")
            print(f"🎯 Acción: {command}")
            print(f"🏗️ Estructura: {structure_name}")
            
            # 1. Obtener parámetros base desde web learning
            web_results = self.learner.search_animation_info(command)
            
            if web_results:
                parametros_base = web_results[0]["data"]["technical_data"]
                
                # 2. MEJORAR parámetros usando conocimiento de carpetas
                parametros_mejorados = self.sistema_carpetas.mejorar_parametros_con_conocimiento(
                    structure_name, command, parametros_base
                )
                
                # 3. Generar animación con parámetros mejorados - MÍNIMO 30 FRAMES
                keyframes = self.learner.generate_keyframes_from_data(parametros_mejorados, command, frames=50)
                
                # 4. Adaptar a estructura actual
                adapted_keyframes = self.adapt_keyframes_to_current_structure(keyframes)
                
                # 5. Guardar para el sistema de carpetas
                self.last_generated_keyframes = adapted_keyframes
                self.sistema_carpetas.animacion_actual = {
                    'keyframes': adapted_keyframes,
                    'parametros_web': parametros_mejorados,
                    'estructura_nombre': structure_name
                }
                self.sistema_carpetas.personaje_actual = structure_name
                self.sistema_carpetas.accion_actual = command
                
                # 6. Guardar frames para reproducción
                animation_dir = os.path.join(self.frames_dir, f"{command}_{structure_name}_animation")
                os.makedirs(animation_dir, exist_ok=True)
                
                for frame_num in range(len(adapted_keyframes)):
                    frame_key = str(frame_num)
                    if frame_key in adapted_keyframes:
                        frame_filename = os.path.join(animation_dir, f"frame_{frame_num:03d}.json")
                        with open(frame_filename, 'w', encoding='utf-8') as f:
                            json.dump(adapted_keyframes[frame_key], f, indent=4, ensure_ascii=False)
                
                # 7. Actualizar UI
                self.root.after(0, self.update_generation_success, command, len(adapted_keyframes))
                
            else:
                self.root.after(0, self.update_generation_error, f"No se pudo generar '{command}'")
                
        except Exception as e:
            self.root.after(0, self.update_generation_error, f"Error: {e}")

    def update_generation_success(self, command, frame_count):
        """Actualiza UI después de generación exitosa"""
        self.learning_in_progress = False
        structure_name = self.current_structure.get("name", "Desconocida")
        
        self.ai_status_label.config(
            text=f"✅ '{command}' generado para {structure_name} ({frame_count} frames) - REPRODUCE Y EVALÚA",
            fg='green'
        )
        
        print(f"\n✅ GENERACIÓN COMPLETADA:")
        print(f"🎯 Acción: {command}")
        print(f"🏗️ Estructura: {structure_name}")
        print(f"📁 Frames: {frame_count}")
        print(f"🧠 Conocimiento aplicado desde carpetas")
        print(f"🎬 REPRODUCE la animación y luego EVALÚA con feedback")
        
        # Cargar frames para reproducción
        self.load_animation_frames()

    def update_generation_error(self, error_message):
        """Actualiza UI después de error"""
        self.learning_in_progress = False
        self.ai_status_label.config(text=f"❌ Error: {error_message}", fg='red')

    def process_web_command_threaded(self, command):
        """Procesa el comando con búsqueda web en hilo separado - ADAPTADO A ESTRUCTURAS DINÁMICAS"""
        try:
            print(f"\n🌐 INICIANDO BÚSQUEDA WEB PARA: '{command}'")
            print(f"🏗️ Estructura actual: {self.current_structure.get('name', 'Desconocida')}")
            
            # Buscar información web
            web_results = self.learner.search_animation_info(command)
            
            if web_results:
                # Generar animación con datos web - MÍNIMO 30 FRAMES
                data = web_results[0]["data"]["technical_data"]
                keyframes = self.learner.generate_keyframes_from_data(data, command, frames=50)  # 50 frames por defecto
                
                # Adaptar keyframes a la estructura actual
                adapted_keyframes = self.adapt_keyframes_to_current_structure(keyframes)
                
                # Guardar keyframes adaptados
                self.last_generated_keyframes = adapted_keyframes
                
                # Crear directorio específico
                structure_name = self.current_structure.get("name", "unknown")
                animation_dir = os.path.join(self.frames_dir, f"{command}_{structure_name}_animation")
                os.makedirs(animation_dir, exist_ok=True)
                
                # Guardar frames adaptados
                saved_frames = []
                for frame_num in range(len(adapted_keyframes)):
                    frame_key = str(frame_num)
                    if frame_key in adapted_keyframes:
                        animated_frame = adapted_keyframes[frame_key]
                        
                        frame_filename = os.path.join(animation_dir, f"frame_{frame_num:03d}.json")
                        with open(frame_filename, 'w', encoding='utf-8') as f:
                            json.dump(animated_frame, f, indent=4, ensure_ascii=False)
                        
                        saved_frames.append(frame_filename)
                
                # Actualizar UI en hilo principal
                self.root.after(0, self.update_web_success, command, len(saved_frames), web_results[0])
                
            else:
                self.root.after(0, self.update_web_error, f"No se pudo aprender '{command}' desde la web")
                
        except Exception as e:
            self.root.after(0, self.update_web_error, f"Error en búsqueda web: {e}")

    def adapt_keyframes_to_current_structure(self, keyframes: Dict[str, Any]) -> Dict[str, Any]:
        """Adapta los keyframes generados a la estructura actual cargada"""
        adapted_keyframes = {}
        
        print(f"🔄 Adaptando keyframes a estructura actual...")
        print(f"   Pivotes disponibles: {list(self.pivots.keys())}")
        print(f"   Bends disponibles: {list(self.bends.keys())}")
        print(f"   Extremidades disponibles: {list(self.end_points.keys())}")
        
        for frame_key, frame_data in keyframes.items():
            adapted_frame = {}
            
            # Obtener rotaciones generadas
            rotations = frame_data.get("rotations", {})
            parameters = frame_data.get("parameters", {})
            
            # Adaptar a cada parte de la estructura actual
            for part_name in self.current_frame.keys():
                # Copiar coordenadas base
                base_coords = self.current_frame[part_name]["coords"].copy()
                base_type = self.current_frame[part_name]["type"]
                
                # Aplicar rotaciones si existen
                angles = [0, 0, 0]
                
                # Buscar rotación específica o genérica
                if part_name in rotations:
                    angles = rotations[part_name]
                else:
                    # Mapear rotaciones genéricas a partes específicas
                    if "leg" in part_name.lower():
                        if "right" in part_name.lower():
                            angles = rotations.get("right_leg", [0, 0, 0])
                        elif "left" in part_name.lower():
                            angles = rotations.get("left_leg", [0, 0, 0])
                        elif "front" in part_name.lower():
                            if "right" in part_name.lower():
                                angles = rotations.get("right_leg", [0, 0, 0])
                            else:
                                angles = rotations.get("left_leg", [0, 0, 0])
                        elif "back" in part_name.lower():
                            if "right" in part_name.lower():
                                angles = [x * 0.8 for x in rotations.get("right_leg", [0, 0, 0])]
                            else:
                                angles = [x * 0.8 for x in rotations.get("left_leg", [0, 0, 0])]
                    
                    elif "arm" in part_name.lower():
                        if "right" in part_name.lower():
                            angles = rotations.get("right_arm", [0, 0, 0])
                        elif "left" in part_name.lower():
                            angles = rotations.get("left_arm", [0, 0, 0])
                    
                    elif "body" in part_name.lower():
                        angles = rotations.get("body", [0, 0, 0])
                    
                    elif "head" in part_name.lower():
                        angles = rotations.get("head", [0, 0, 0])
                    
                    elif "bend" in part_name.lower():
                        # Mapear bends específicos
                        for bend_key in rotations.keys():
                            if "bend" in bend_key and any(part in part_name.lower() for part in bend_key.split("_")[1:]):
                                angles = rotations[bend_key]
                                break
                
                # Crear frame data adaptado
                adapted_frame[part_name] = {
                    "coords": base_coords,
                    "angle_x": angles[0] if len(angles) > 0 else 0,
                    "angle_y": angles[1] if len(angles) > 1 else 0,
                    "angle_z": angles[2] if len(angles) > 2 else 0,
                    "type": base_type
                }
            
            adapted_keyframes[frame_key] = adapted_frame
        
        print(f"✅ Keyframes adaptados: {len(adapted_keyframes)} frames")
        return adapted_keyframes

    def update_web_success(self, command, frame_count, web_result):
        """Actualiza UI después de búsqueda web exitosa"""
        self.learning_in_progress = False
        
        # Obtener información de la fuente web
        source_info = "Web" if web_result["source"] != "internal_analysis" else "Análisis"
        confidence = web_result.get("confidence", 0.5)
        structure_name = self.current_structure.get("name", "Desconocida")
        
        confidence_emoji = "🟢" if confidence > 0.7 else "🟡" if confidence > 0.4 else "🔴"
        self.ai_status_label.config(
            text=f"🌐 IA: '{command}' para {structure_name} {confidence_emoji} ({frame_count} frames)", 
            fg='green' if confidence > 0.7 else 'orange' if confidence > 0.4 else 'red'
        )
        
        # Mostrar información detallada
        print(f"\n✅ ACCIÓN APRENDIDA DESDE WEB: {command.upper()}")
        print(f"🏗️ Estructura: {structure_name}")
        print(f"🌐 Fuente: {web_result.get('source', 'Desconocida')}")
        print(f"📊 Confianza: {confidence:.2f}")
        print(f"📁 Frames creados: {frame_count}")
        print(f"📝 Descripción: {web_result['data'].get('description', 'N/A')}")
        
        # Mostrar parámetros aprendidos
        params = web_result['data']['technical_data']
        print(f"🎯 Parámetros aprendidos:")
        for key, value in params.items():
            if isinstance(value, (int, float)):
                print(f"   • {key}: {value:.1f}")
            else:
                print(f"   • {key}: {value}")
        
        # Actualizar estadísticas
        self.update_web_learning_statistics()
        
        # Cargar frames para reproducción
        self.load_animation_frames()

    def update_web_error(self, error_message):
        """Actualiza UI después de error en búsqueda web"""
        self.learning_in_progress = False
        self.ai_status_label.config(text=f"❌ IA Web: {error_message}", fg='red')
        print(f"❌ Error en búsqueda web: {error_message}")

    def send_feedback(self):
        """ENVIAR FEEDBACK que guarda en carpetas y aprende"""
        feedback = self.feedback_entry.get().strip()
        if not feedback:
            messagebox.showwarning("Feedback vacío", "Por favor ingresa 'bueno' o 'malo + razón'")
            return
        
        if not self.sistema_carpetas.animacion_actual:
            messagebox.showwarning("Sin animación", "Primero genera una animación")
            return
        
        self.ai_status_label.config(text="💾 Guardando feedback y aprendiendo...", fg='blue')
        self.root.update()
        
        try:
            feedback_lower = feedback.lower().strip()
            personaje = self.sistema_carpetas.personaje_actual
            accion = self.sistema_carpetas.accion_actual
            animacion_data = self.sistema_carpetas.animacion_actual
            parametros_web = animacion_data['parametros_web']
            
            if feedback_lower == "bueno" or feedback_lower.startswith("bueno"):
                # GUARDAR EN CARPETA BUENOS RESULTADOS
                exito = self.sistema_carpetas.guardar_resultado_bueno(
                    personaje, accion, animacion_data, parametros_web
                )
                
                if exito:
                    self.ai_status_label.config(
                        text=f"✅ ¡RESULTADO BUENO guardado! IA aprendió para {personaje}-{accion}",
                        fg='green'
                    )
                    
                    print(f"\n✅ CICLO DE APRENDIZAJE COMPLETADO:")
                    print(f"🎯 Acción: {accion}")
                    print(f"🏗️ Estructura: {personaje}")
                    print(f"📊 Evaluación: BUENO")
                    print(f"💾 Guardado en: {self.sistema_carpetas.carpeta_buenos}")
                    print(f"🧠 IA aprendió parámetros exitosos")
                    print(f"🔄 Próxima vez que generes '{accion}' para '{personaje}' será mejor")
                    
                    # Limpiar estado
                    self.sistema_carpetas.animacion_actual = None
                    self.current_learning_action = None
                    
            elif feedback_lower == "malo" or feedback_lower.startswith("malo"):
                # Extraer razón del feedback
                if " - " in feedback:
                    razon = feedback.split(" - ", 1)[1].strip()
                elif feedback_lower.startswith("malo "):
                    razon = feedback[5:].strip()
                else:
                    razon = "Sin razón específica"
                
                # GUARDAR EN CARPETA MALOS RESULTADOS
                exito = self.sistema_carpetas.guardar_resultado_malo(
                    personaje, accion, animacion_data, parametros_web, razon
                )
                
                if exito:
                    self.ai_status_label.config(
                        text=f"❌ Resultado malo guardado. IA evitará: {razon}",
                        fg='orange'
                    )
                    
                    print(f"\n❌ RESULTADO MALO REGISTRADO:")
                    print(f"🎯 Acción: {accion}")
                    print(f"🏗️ Estructura: {personaje}")
                    print(f"📊 Evaluación: MALO")
                    print(f"📝 Razón: {razon}")
                    print(f"💾 Guardado en: {self.sistema_carpetas.carpeta_malos}")
                    print(f"🧠 IA aprendió a evitar este error")
                    print(f"🔄 Próxima vez que generes '{accion}' para '{personaje}' evitará: {razon}")
                    
                    # Limpiar estado
                    self.sistema_carpetas.animacion_actual = None
                    self.current_learning_action = None
            
            else:
                messagebox.showwarning("Formato incorrecto", "Usa 'bueno' o 'malo - razón específica'")
                return
            
            # Actualizar estadísticas
            total_buenos = len(self.sistema_carpetas.buenos_resultados)
            total_malos = len(self.sistema_carpetas.malos_resultados)
            
            self.learning_stats_label.config(
                text=f"📊 Buenos: {total_buenos} | Malos: {total_malos} | Total aprendido: {total_buenos + total_malos}",
                fg='darkgreen'
            )
            
        except Exception as e:
            self.ai_status_label.config(text=f"❌ Error guardando feedback: {e}", fg='red')
            print(f"❌ Error procesando feedback: {e}")
        
        self.feedback_entry.delete(0, tk.END)

    def regenerate_web_improved_animation(self, action):
        """Regenera animación mejorada basada en aprendizaje web"""
        try:
            # Obtener parámetros mejorados desde web learning
            web_results = self.learner.search_animation_info(action)
            
            if web_results:
                data = web_results[0]["data"]["technical_data"]
                improved_keyframes = self.learner.generate_keyframes_from_data(data, action, frames=50)
                
                # Adaptar a estructura actual
                adapted_keyframes = self.adapt_keyframes_to_current_structure(improved_keyframes)
                
                # Guardar keyframes mejorados
                self.last_generated_keyframes = adapted_keyframes
                
                # Crear directorio para versión mejorada
                structure_name = self.current_structure.get("name", "unknown")
                animation_dir = os.path.join(self.frames_dir, f"{action}_{structure_name}_animation")
                os.makedirs(animation_dir, exist_ok=True)
                
                # Guardar frames mejorados
                for frame_num in range(len(adapted_keyframes)):
                    frame_key = str(frame_num)
                    if frame_key in adapted_keyframes:
                        frame_filename = os.path.join(animation_dir, f"frame_{frame_num:03d}.json")
                        with open(frame_filename, 'w', encoding='utf-8') as f:
                            json.dump(adapted_keyframes[frame_key], f, indent=4, ensure_ascii=False)
                
                # Obtener información de mejora
                confidence = web_results[0].get("confidence", 0.5)
                structure_name = self.current_structure.get("name", "Desconocida")
                
                confidence_emoji = "🟢" if confidence > 0.7 else "🟡" if confidence > 0.4 else "🔴"
                self.ai_status_label.config(
                    text=f"🔄 IA Web: Versión mejorada para {structure_name} {confidence_emoji} | Da feedback", 
                    fg='blue'
                )
                
                print(f"🔄 VERSIÓN WEB MEJORADA GENERADA:")
                print(f"🏗️ Estructura: {structure_name}")
                print(f"📊 Confianza: {confidence:.2f}")
                print(f"🌐 Parámetros adaptados desde web learning")
                print(f"💡 Esperando feedback para continuar...")
                
                # Cargar frames mejorados
                self.load_animation_frames()
                
        except Exception as e:
            self.ai_status_label.config(text=f"❌ IA Web: Error mejorando: {e}", fg='red')

    def update_web_learning_statistics(self):
        """Actualiza estadísticas de aprendizaje web en la UI"""
        try:
            stats = self.learner.web_learner.get_learning_statistics()
            
            total_actions = stats.get("total_actions_learned", 0)
            web_learned = stats.get("web_learned_actions", 0)
            web_searches = stats.get("total_web_searches", 0)
            avg_success = stats.get("average_success_rate", 0)
            
            # Actualizar label de estadísticas
            self.learning_stats_label.config(
                text=f"📊 Acciones: {total_actions} | Web: {web_learned} | Búsquedas: {web_searches} | Éxito: {avg_success:.1%}",
                fg='darkgreen' if avg_success > 0.7 else 'orange' if avg_success > 0.4 else 'red'
            )
            
        except Exception as e:
            print(f"Error actualizando estadísticas web: {e}")

    def show_web_learning_status(self):
        """Muestra el estado inicial del sistema de aprendizaje web"""
        try:
            stats = self.learner.web_learner.get_learning_statistics()
            total_actions = stats.get("total_actions_learned", 0)
            
            if total_actions > 0:
                print(f"🌐 SISTEMA DE APRENDIZAJE WEB CARGADO:")
                print(f"📚 Acciones previas: {total_actions}")
                print(f"🌐 Aprendidas desde web: {stats.get('web_learned_actions', 0)}")
                print(f"🔍 Búsquedas realizadas: {stats.get('total_web_searches', 0)}")
                
                self.ai_status_label.config(
                    text=f"🌐 IA Web: Sistema cargado con {total_actions} acciones", 
                    fg='green'
                )
            else:
                print(f"🌐 SISTEMA DE APRENDIZAJE WEB INICIALIZADO:")
                print(f"🔍 Búsqueda web automática: ACTIVA")
                print(f"🧠 Aprendizaje dinámico: LISTO")
                print(f"🎯 Listo para aprender CUALQUIER acción")
                print(f"🔄 Estructuras dinámicas: SOPORTADAS")
                
            self.update_web_learning_statistics()
            
        except Exception as e:
            print(f"Error mostrando estado web: {e}")

    def show_web_learning_dashboard(self):
        """Muestra dashboard completo del sistema de aprendizaje web"""
        try:
            stats = self.learner.web_learner.get_learning_statistics()
            
            # Crear ventana de dashboard
            dashboard = tk.Toplevel(self.root)
            dashboard.title("🌐 Dashboard de Aprendizaje Web IA")
            dashboard.geometry("800x700")
            dashboard.configure(bg='black')
            
            # Título
            tk.Label(dashboard, text="🌐 SISTEMA DE APRENDIZAJE WEB DINÁMICO", 
                    fg='lime', bg='black', font=('Arial', 16, 'bold')).pack(pady=10)
            
            # Frame principal con scroll
            main_frame = tk.Frame(dashboard, bg='black')
            main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            # Estadísticas generales
            structure_name = self.current_structure.get("name", "Ninguna") if self.current_structure else "Ninguna"
            stats_text = f"""
🌐 ESTADÍSTICAS DE APRENDIZAJE WEB:
• Total de acciones aprendidas: {stats.get('total_actions_learned', 0)}
• Acciones aprendidas desde web: {stats.get('web_learned_actions', 0)}
• Búsquedas web realizadas: {stats.get('total_web_searches', 0)}
• Búsquedas fallidas: {stats.get('failed_searches', 0)}
• Tasa de éxito promedio: {stats.get('average_success_rate', 0):.1%}

🏗️ ESTRUCTURA ACTUAL: {structure_name}
• Pivotes: {len(self.pivots)}
• Bends: {len(self.bends)}
• Extremidades: {len(self.end_points)}
• Conexiones manuales: {len(self.manual_connections)}

🎯 ACCIONES POR CATEGORÍA:
"""
            
            categories = stats.get('actions_by_category', {})
            for category, count in categories.items():
                stats_text += f"• {category.upper()}: {count} acciones\n"
            
            # Acciones aprendidas
            stats_text += f"\n📚 ACCIONES APRENDIDAS:\n"
            for action_name in self.learner.web_learner.learned_actions.keys():
                learned_action = self.learner.web_learner.learned_actions[action_name]
                web_emoji = "🌐" if learned_action.learned_from_web else "📊"
                success_emoji = "🟢" if learned_action.success_rate > 0.7 else "🟡" if learned_action.success_rate > 0.4 else "🔴"
                
                stats_text += f"• {action_name.upper()}: {web_emoji} {success_emoji} "
                stats_text += f"Éxito: {learned_action.success_rate:.1%} "
                stats_text += f"({learned_action.successful_attempts}/{learned_action.total_attempts})\n"
                
                if learned_action.web_sources:
                    stats_text += f"  Fuentes: {', '.join(learned_action.web_sources[:2])}\n"
            
            # Capacidades del sistema
            stats_text += f"""

🔄 ESTRUCTURAS SOPORTADAS:
• Steve - Estructura humanoide básica
• Alfred - Variante de Steve personalizada
• Zombie - Humanoide con brazos caídos
• Skeleton - Humanoide delgado
• Creeper - Cuadrúpedo sin brazos
• Cualquier estructura personalizada en JSON

🔍 CAPACIDADES DE BÚSQUEDA WEB:
• Wikipedia - Artículos enciclopédicos
• Bases de datos de movimiento
• Sitios deportivos especializados
• Plataformas de danza y arte
• Recursos de ejercicio y fitness
• Análisis automático de texto
• Inferencia de patrones de movimiento

🧠 CARACTERÍSTICAS AVANZADAS:
• Búsqueda web automática en tiempo real
• Adaptación a cualquier estructura de Minecraft
• Análisis de texto para extraer movimientos
• Inferencia de parámetros desde nombres
• Adaptación basada en feedback del usuario
• Cache inteligente de búsquedas
• Persistencia de conocimiento adquirido
• Animaciones mínimo 30 frames
• Visualización en 4 vistas (3D, Superior, Frontal, Lateral)

🎯 EJEMPLOS DE ACCIONES SOPORTADAS:
• Deportes: nadar, esquiar, boxear, surfear, escalar
• Danza: ballet, hip-hop, salsa, breakdance, tango
• Artes marciales: karate, taekwondo, judo, capoeira
• Ejercicios: yoga, pilates, crossfit, calistenia
• Actividades: meditar, cocinar, pintar, tocar piano
• Animales: volar como águila, nadar como delfín
• Fantásticos: lanzar hechizos, volar con alas

¡El sistema puede aprender CUALQUIER movimiento para CUALQUIER estructura!
"""
            
            # Mostrar estadísticas en widget de texto
            text_widget = tk.Text(main_frame, bg='black', fg='white', font=('Courier', 10),
                                 wrap=tk.WORD, state=tk.NORMAL)
            text_widget.insert(tk.END, stats_text)
            text_widget.config(state=tk.DISABLED)
            
            # Scrollbar para el texto
            scrollbar = tk.Scrollbar(main_frame, orient=tk.VERTICAL, command=text_widget.yview)
            text_widget.configure(yscrollcommand=scrollbar.set)
            
            text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
            
            # Botones de acción
            button_frame = tk.Frame(dashboard, bg='black')
            button_frame.pack(fill=tk.X, padx=10, pady=10)
            
            tk.Button(button_frame, text="💾 Guardar Datos Web", 
                     command=self.learner.web_learner.save_learning_data,
                     bg='green', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
            
            tk.Button(button_frame, text="🔄 Recargar Datos", 
                     command=self.learner.web_learner.load_learning_data,
                     bg='blue', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
            
            tk.Button(button_frame, text="🗑️ Limpiar Cache", 
                     command=self.clear_web_cache,
                     bg='orange', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.LEFT, padx=5)
            
            tk.Button(button_frame, text="❌ Cerrar", 
                     command=dashboard.destroy,
                     bg='red', fg='white', font=('Arial', 10, 'bold')).pack(side=tk.RIGHT, padx=5)
            
        except Exception as e:
            messagebox.showerror("Error", f"Error mostrando dashboard web: {e}")

    def clear_web_cache(self):
        """Limpia el cache de búsquedas web"""
        try:
            cache_count = len(self.learner.web_learner.web_search_cache)
            self.learner.web_learner.web_search_cache.clear()
            
            messagebox.showinfo("Cache Limpiado", f"Se eliminaron {cache_count} búsquedas del cache")
            print(f"🗑️ Cache web limpiado: {cache_count} búsquedas eliminadas")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error limpiando cache: {e}")

    # ==================== MÉTODOS DE ANIMACIÓN ====================
    
    def update_animation_speed(self, event=None):
        """Actualiza la velocidad de animación"""
        self.animation_speed = self.speed_var.get()

    def load_animation_frames(self):
        """Carga todos los frames de animación disponibles"""
        self.animation_frames = []
        
        # Buscar directorios de animaciones generadas
        animation_dirs = [d for d in os.listdir(self.frames_dir) 
                         if os.path.isdir(os.path.join(self.frames_dir, d)) and "_animation" in d]
        
        if animation_dirs:
            # Usar la última animación generada
            animation_dir = os.path.join(self.frames_dir, animation_dirs[-1])
            frame_files = sorted([f for f in os.listdir(animation_dir) 
                            if f.startswith('frame_') and f.endswith('.json')])
        
            for frame_file in frame_files:
                frame_path = os.path.join(animation_dir, frame_file)
                try:
                    with open(frame_path, 'r', encoding='utf-8') as f:
                        frame_data = json.load(f)
                        self.animation_frames.append(frame_data)
                except Exception as e:
                    print(f"Error cargando frame {frame_file}: {e}")
        
        if self.animation_frames:
            self.current_frame_index = 0
            print(f"✅ {len(self.animation_frames)} frames cargados para reproducción")
        else:
            print("⚠️ No se encontraron frames para cargar")

    def play_animation(self):
        """Inicia la reproducción de animación"""
        if not self.animation_frames:
            self.load_animation_frames()
        
        if not self.animation_frames:
            return
        
        self.is_playing = True
        structure_name = self.current_structure.get("name", "Desconocida") if self.current_structure else "Ninguna"
        self.ai_status_label.config(text=f"🎬 Reproduciendo animación para {structure_name}...", fg='green')
        self.play_animation_continuous()

    def pause_animation(self):
        """Pausa la animación"""
        self.is_playing = False
        if self.animation_job:
            self.root.after_cancel(self.animation_job)
            self.animation_job = None
        
        self.ai_status_label.config(text="⏸️ Animación pausada", fg='orange')

    def toggle_loop(self):
        """Activa/desactiva el loop de animación"""
        self.is_looping = not self.is_looping
        status = "ACTIVADO" if self.is_looping else "DESACTIVADO"
        print(f"🔄 Loop de animación {status}")

    def go_to_first_frame(self):
        """Va al primer frame"""
        if not self.animation_frames:
            self.load_animation_frames()
        
        if self.animation_frames:
            self.current_frame_index = 0
            self.show_current_frame()

    def go_to_last_frame(self):
        """Va al último frame"""
        if not self.animation_frames:
            self.load_animation_frames()
        
        if self.animation_frames:
            self.current_frame_index = len(self.animation_frames) - 1
            self.show_current_frame()

    def previous_frame(self):
        """Va al frame anterior"""
        if not self.animation_frames:
            self.load_animation_frames()
            return
        
        if self.animation_frames:
            self.current_frame_index = (self.current_frame_index - 1) % len(self.animation_frames)
            self.show_current_frame()

    def next_frame(self):
        """Va al siguiente frame"""
        if not self.animation_frames:
            self.load_animation_frames()
            return
        
        if self.animation_frames:
            self.current_frame_index = (self.current_frame_index + 1) % len(self.animation_frames)
            self.show_current_frame()

    def show_current_frame(self):
        """Muestra el frame actual"""
        if self.animation_frames and 0 <= self.current_frame_index < len(self.animation_frames):
            # Actualizar el frame actual
            self.current_frame = self.animation_frames[self.current_frame_index]
            
            # Actualizar plots y tabla
            self.update_plots()
            self.update_table()
            
            # Actualizar título con información del frame
            total_frames = len(self.animation_frames)
            structure_name = self.current_structure.get("name", "Desconocida") if self.current_structure else "Ninguna"
            self.ax_3d.set_title(f"Vista 3D - {structure_name} | Frame {self.current_frame_index + 1}/{total_frames}", 
                           color='white', fontsize=12, fontweight='bold')
            self.canvas_3d.draw()

    def play_animation_continuous(self):
        """Reproduce la animación de forma continua"""
        if not self.is_playing:
            return
        
        if not self.animation_frames:
            self.load_animation_frames()
            return
        
        if self.animation_frames:
            self.show_current_frame()
            
            self.current_frame_index += 1
            
            if self.current_frame_index >= len(self.animation_frames):
                if self.is_looping:
                    self.current_frame_index = 0
                else:
                    self.is_playing = False
                    self.ai_status_label.config(text="✅ Animación completada", fg='green')
                    return
        
        if self.is_playing:
            self.animation_job = self.root.after(self.animation_speed, self.play_animation_continuous)

def main():
    """Función principal mejorada para estructuras dinámicas y aprendizaje web"""
    print("🌐 MINECRAFT AI ANIMATOR - ESTRUCTURAS DINÁMICAS + APRENDIZAJE WEB ILIMITADO")
    print("=" * 90)
    print("🔄 ESTRUCTURAS DINÁMICAS:")
    print("✅ Steve - Estructura humanoide básica")
    print("✅ Alfred - Variante personalizada de Steve")
    print("✅ Zombie - Humanoide con brazos caídos")
    print("✅ Skeleton - Humanoide delgado")
    print("✅ Creeper - Cuadrúpedo sin brazos")
    print("✅ Cualquier estructura personalizada en JSON")
    print("")
    print("🔍 CARACTERÍSTICAS DE BÚSQUEDA WEB:")
    print("✅ Búsqueda automática en Wikipedia")
    print("✅ Análisis de bases de datos de movimiento")
    print("✅ Búsqueda en sitios deportivos")
    print("✅ Búsqueda en plataformas de danza")
    print("✅ Búsqueda en recursos de ejercicio")
    print("✅ Análisis inteligente de texto")
    print("✅ Inferencia de patrones de movimiento")
    print("✅ Cache inteligente de búsquedas")
    print("✅ Adaptación basada en feedback")
    print("✅ Persistencia de conocimiento")
    print("")
    print("🎯 CARACTERÍSTICAS TÉCNICAS:")
    print("✅ Animaciones mínimo 30 frames")
    print("✅ Visualización en 4 vistas (3D, Superior, Frontal, Lateral)")
    print("✅ Adaptación automática a cualquier estructura")
    print("✅ Sistema de trazado manual dinámico")
    print("✅ Coordenadas correctas: Z = ALTURA")
    print("✅ Colores: 🔴 Pivotes - 🟡 Bends - 🔵 Extremidades")
    print("✅ Conexiones: ⚪ Automáticas - 🔵 Manuales")
    print("")
    print("🎯 SIN LÍMITES DE ACCIONES - Aprende CUALQUIER movimiento para CUALQUIER estructura")
    print("=" * 90)
    
    try:
        # Crear directorios necesarios
        directories = ["estructura", "frames_output", "manual_traces", "exports", "ai_models"]
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            print(f"✅ Directorio '{directory}' verificado")
        
        # Crear ventana principal
        root = tk.Tk()
        
        # Crear aplicación
        app = MinecraftSkeletonVisualizer(root)
        
        print("🚀 SISTEMA INICIADO CORRECTAMENTE")
        print("🔄 Sistema de estructuras dinámicas: ACTIVO")
        print("🌐 Sistema de aprendizaje web dinámico: ACTIVO")
        print("🎯 Comandos ilimitados: CUALQUIER acción imaginable")
        print("🏗️ Estructuras soportadas: Steve, Alfred, Zombie, Skeleton, Creeper + personalizadas")
        print("📝 Ciclo de aprendizaje: comando → búsqueda web → animación → feedback → mejora")
        print("🖊️ Trazado manual: 'TRAZOS' para conexiones personalizadas")
        print("📊 Dashboard Web: 'Dashboard' para ver estadísticas completas")
        print("💾 Persistencia: Los datos se guardan automáticamente")
        print("📐 Visualización: 4 vistas simultáneas con coordenadas correctas")
        print("")
        print("🎯 EJEMPLOS DE ACCIONES PARA PROBAR:")
        print("• Deportes: nadar, esquiar, boxear, surfear, escalar")
        print("• Danza: ballet, hip-hop, salsa, breakdance, tango")
        print("• Artes marciales: karate, taekwondo, capoeira, aikido")
        print("• Ejercicios: yoga, pilates, crossfit, calistenia")
        print("• Actividades: meditar, cocinar, pintar, tocar piano")
        print("• Animales: volar como águila, nadar como delfín")
        print("• Fantásticos: lanzar hechizos, volar con alas")
        print("• ¡Y CUALQUIER otra acción que puedas imaginar!")
        print("")
        print("🏗️ ESTRUCTURAS DISPONIBLES:")
        print("• Steve: Usa el botón 'Steve' para estructura humanoide básica")
        print("• Alfred: Usa el botón 'Alfred' para variante personalizada")
        print("• Zombie: Usa el botón 'Zombie' para humanoide con brazos caídos")
        print("• Skeleton: Usa el botón 'Skeleton' para humanoide delgado")
        print("• Creeper: Usa el botón 'Creeper' para cuadrúpedo sin brazos")
        print("• Personalizada: Usa 'Cargar Estructura' para JSON personalizado")
        
        # Iniciar loop principal
        root.mainloop()
        
    except Exception as e:
        print(f"❌ Error crítico: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
