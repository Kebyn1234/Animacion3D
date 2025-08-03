#!/usr/bin/env python3
"""
Configuración global del sistema de animación Minecraft AI
"""

import os
from pathlib import Path

# Configuración de directorios
BASE_DIR = Path(__file__).parent
STRUCTURE_DIR = BASE_DIR / "estructura"
FRAMES_DIR = BASE_DIR / "frames_output"
LOGS_DIR = BASE_DIR / "logs"
EXPORTS_DIR = BASE_DIR / "exports"
TEMP_DIR = BASE_DIR / "temp"

# Crear directorios si no existen
for directory in [STRUCTURE_DIR, FRAMES_DIR, LOGS_DIR, EXPORTS_DIR, TEMP_DIR]:
    directory.mkdir(exist_ok=True)

# Configuración de visualización
VISUALIZATION_CONFIG = {
    "background_color": "black",
    "pivot_color": "red",
    "bend_color": "yellow",
    "connection_color": "white",
    "manual_connection_color": "cyan",
    "selection_color": "lime",
    "pivot_size": 12,
    "bend_size": 10,
    "line_width": 2,
    "manual_line_width": 4,
    "grid_alpha": 0.3,
    "axis_limits": {
        "x": (-15, 15),
        "y": (-15, 30),
        "z": (-15, 15)
    }
}

# Configuración de animación
ANIMATION_CONFIG = {
    "default_fps": 30,
    "default_duration": 2.0,  # segundos
    "min_frames": 10,
    "max_frames": 300,
    "default_speed": 150,  # ms entre frames
    "interpolation_method": "linear",
    "export_formats": ["json", "mimodel", "csv"]
}

# Configuración de IA
AI_CONFIG = {
    "learning_rate": 0.1,
    "confidence_threshold": 0.7,
    "max_feedback_history": 1000,
    "default_animation_parameters": {
        "leg_amplitude": 45,
        "arm_amplitude": 25,
        "body_bounce": 3,
        "cycle_duration": 1.5
    },
    "supported_commands": [
        "caminar", "correr", "saltar", "bailar",
        "walk", "run", "jump", "dance",
        "agacharse", "crouch", "saludar", "wave"
    ]
}

# Configuración de Mine-imator
MINEIMATOR_CONFIG = {
    "default_texture_size": [64, 64],
    "supported_versions": ["1.2.0", "1.3.0", "2.0.0"],
    "export_precision": 3,  # decimales
    "coordinate_system": "mineimator",  # "mineimator" o "standard"
    "default_project_settings": {
        "fps": 30,
        "resolution": [1920, 1080],
        "quality": "high"
    }
}

# Configuración de logging
LOGGING_CONFIG = {
    "level": "INFO",
    "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    "file_handler": True,
    "console_handler": True,
    "max_log_size": 10 * 1024 * 1024,  # 10MB
    "backup_count": 5
}

# Configuración de interfaz
UI_CONFIG = {
    "window_size": "1600x1000",
    "min_window_size": "1200x800",
    "theme": "dark",
    "font_family": "Arial",
    "font_sizes": {
        "title": 14,
        "button": 8,
        "label": 9,
        "text": 10
    },
    "colors": {
        "bg_primary": "darkgray",
        "bg_secondary": "lightgray",
        "text_primary": "black",
        "text_secondary": "white",
        "accent": "lime",
        "warning": "orange",
        "error": "red",
        "success": "green"
    }
}

# Configuración de trazado manual
TRACING_CONFIG = {
    "click_tolerance": 2.0,  # unidades
    "selection_highlight_size": 1.5,
    "max_connections_per_point": 10,
    "auto_save_traces": True,
    "trace_file_format": "json",
    "undo_history_size": 50
}

# Configuración de exportación
EXPORT_CONFIG = {
    "default_format": "json",
    "include_metadata": True,
    "compress_output": False,
    "backup_before_export": True,
    "export_animations": True,
    "export_structures": True,
    "export_learning_data": False
}

# Funciones de utilidad para configuración
def get_config_value(section: str, key: str, default=None):
    """Obtiene un valor de configuración"""
    config_map = {
        "visualization": VISUALIZATION_CONFIG,
        "animation": ANIMATION_CONFIG,
        "ai": AI_CONFIG,
        "mineimator": MINEIMATOR_CONFIG,
        "logging": LOGGING_CONFIG,
        "ui": UI_CONFIG,
        "tracing": TRACING_CONFIG,
        "export": EXPORT_CONFIG
    }
    
    if section in config_map:
        return config_map[section].get(key, default)
    return default

def update_config_value(section: str, key: str, value):
    """Actualiza un valor de configuración"""
    config_map = {
        "visualization": VISUALIZATION_CONFIG,
        "animation": ANIMATION_CONFIG,
        "ai": AI_CONFIG,
        "mineimator": MINEIMATOR_CONFIG,
        "logging": LOGGING_CONFIG,
        "ui": UI_CONFIG,
        "tracing": TRACING_CONFIG,
        "export": EXPORT_CONFIG
    }
    
    if section in config_map:
        config_map[section][key] = value
        return True
    return False

def save_config_to_file(filename: str = "config.json"):
    """Guarda la configuración actual a un archivo"""
    import json
    
    config_data = {
        "visualization": VISUALIZATION_CONFIG,
        "animation": ANIMATION_CONFIG,
        "ai": AI_CONFIG,
        "mineimator": MINEIMATOR_CONFIG,
        "logging": LOGGING_CONFIG,
        "ui": UI_CONFIG,
        "tracing": TRACING_CONFIG,
        "export": EXPORT_CONFIG
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(config_data, f, indent=4, ensure_ascii=False)

def load_config_from_file(filename: str = "config.json"):
    """Carga la configuración desde un archivo"""
    import json
    
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            config_data = json.load(f)
        
        # Actualizar configuraciones globales
        globals().update({
            "VISUALIZATION_CONFIG": config_data.get("visualization", VISUALIZATION_CONFIG),
            "ANIMATION_CONFIG": config_data.get("animation", ANIMATION_CONFIG),
            "AI_CONFIG": config_data.get("ai", AI_CONFIG),
            "MINEIMATOR_CONFIG": config_data.get("mineimator", MINEIMATOR_CONFIG),
            "LOGGING_CONFIG": config_data.get("logging", LOGGING_CONFIG),
            "UI_CONFIG": config_data.get("ui", UI_CONFIG),
            "TRACING_CONFIG": config_data.get("tracing", TRACING_CONFIG),
            "EXPORT_CONFIG": config_data.get("export", EXPORT_CONFIG)
        })
        
        return True
    return False

# Inicializar configuración al importar
if __name__ != "__main__":
    # Intentar cargar configuración personalizada
    load_config_from_file()
