#!/usr/bin/env python3
"""
Estructuras específicas de Minecraft
"""

import json
import os
from typing import Dict, List, Any

class MinecraftStructures:
    """Maneja las estructuras de criaturas de Minecraft"""
    
    @staticmethod
    def get_steve_structure() -> Dict[str, Any]:
        """Estructura básica de Steve para Mine-imator"""
        return {
            "name": "Steve",
            "texture": "entity/steve",
            "texture_size": [64, 64],
            "parts": [
                {
                    "name": "body",
                    "position": [0, 12, 0],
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
                            "position": [0, 12, 0],
                            "type": "pivot"
                        },
                        {
                            "name": "right_arm",
                            "position": [-6, 10, 0],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -6
                            }
                        },
                        {
                            "name": "left_arm",
                            "position": [6, 10, 0],
                            "type": "pivot",
                            "bend": {
                                "part": "lower",
                                "axis": ["x"],
                                "direction": ["forward"],
                                "offset": -6
                            }
                        }
                    ]
                },
                {
                    "name": "right_leg",
                    "position": [-2, 12, 0],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -6
                    }
                },
                {
                    "name": "left_leg",
                    "position": [2, 12, 0],
                    "type": "pivot",
                    "bend": {
                        "part": "lower",
                        "axis": ["x"],
                        "direction": ["backward"],
                        "offset": -6
                    }
                }
            ]
        }
    
    @staticmethod
    def get_zombie_structure() -> Dict[str, Any]:
        """Estructura de Zombie"""
        steve = MinecraftStructures.get_steve_structure()
        steve["name"] = "Zombie"
        steve["texture"] = "entity/zombie"
        return steve
    
    @staticmethod
    def get_skeleton_structure() -> Dict[str, Any]:
        """Estructura de Skeleton"""
        steve = MinecraftStructures.get_steve_structure()
        steve["name"] = "Skeleton"
        steve["texture"] = "entity/skeleton"
        return steve
    
    @staticmethod
    def save_structure_to_file(structure: Dict[str, Any], filename: str, directory: str = "estructura"):
        """Guarda una estructura en archivo JSON"""
        os.makedirs(directory, exist_ok=True)
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(structure, f, indent=4, ensure_ascii=False)
        
        print(f"Estructura guardada en: {filepath}")
        return filepath
    
    @staticmethod
    def load_structure_from_file(filepath: str) -> Dict[str, Any]:
        """Carga una estructura desde archivo JSON"""
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    @staticmethod
    def get_all_available_structures() -> List[str]:
        """Obtiene lista de todas las estructuras disponibles"""
        return ["steve", "zombie", "skeleton"]
    
    @staticmethod
    def create_custom_structure(name: str, parts: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Crea una estructura personalizada"""
        return {
            "name": name,
            "texture": f"entity/{name.lower()}",
            "texture_size": [64, 64],
            "parts": parts
        }
