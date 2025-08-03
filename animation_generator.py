#!/usr/bin/env python3
"""
Generador de animaciones para Minecraft
"""

import math
import json
from typing import Dict, List, Tuple
from data_structures import SkeletonStructure, SkeletonPoint

class AnimationGenerator:
    """Genera animaciones para el esqueleto"""
    
    def __init__(self, skeleton: SkeletonStructure):
        self.skeleton = skeleton
        self.animation_patterns = {
            "caminar": {"leg": 45, "arm": 25, "body": 3, "frames": 30},
            "correr": {"leg": 70, "arm": 40, "body": 8, "frames": 20},
            "saltar": {"leg": 90, "arm": 60, "body": 15, "frames": 40},
            "bailar": {"leg": 30, "arm": 50, "body": 10, "frames": 60}
        }
    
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
    
    def generate_walking_animation(self, frames: int = 30) -> List[Dict]:
        """Genera animación de caminar con movimiento jerárquico"""
        animation_frames = []
        
        for frame in range(frames):
            frame_data = {}
            
            # Calcular fase de la animación
            phase = (frame / frames) * 2 * math.pi
            
            # Animación de piernas
            leg_angle = math.sin(phase) * 45
            frame_data["right_leg"] = {"angle_x": leg_angle, "angle_y": 0, "angle_z": 0}
            frame_data["left_leg"] = {"angle_x": -leg_angle, "angle_y": 0, "angle_z": 0}
            
            # Animación de brazos (opuesta a las piernas)
            arm_angle = math.sin(phase + math.pi) * 25
            frame_data["right_arm"] = {"angle_x": arm_angle, "angle_y": 0, "angle_z": 0}
            frame_data["left_arm"] = {"angle_x": -arm_angle, "angle_y": 0, "angle_z": 0}
            
            # Movimiento sutil del cuerpo
            body_movement = math.sin(phase * 2) * 3
            frame_data["body"] = {"angle_x": 0, "angle_y": body_movement, "angle_z": 0}
            
            # Bends (articulaciones) - siguen el movimiento de sus padres
            knee_bend = abs(math.sin(phase)) * 30
            frame_data["bend_right_leg"] = {"angle_x": knee_bend, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_leg"] = {"angle_x": knee_bend, "angle_y": 0, "angle_z": 0}
            
            elbow_bend = abs(math.sin(phase + math.pi)) * 15
            frame_data["bend_right_arm"] = {"angle_x": elbow_bend, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_arm"] = {"angle_x": elbow_bend, "angle_y": 0, "angle_z": 0}
            
            # Calcular posiciones finales aplicando transformaciones jerárquicas
            final_frame = self.apply_hierarchical_transformations(frame_data)
            animation_frames.append(final_frame)
        
        return animation_frames
    
    def generate_running_animation(self, frames: int = 20) -> List[Dict]:
        """Genera animación de correr con movimiento jerárquico"""
        animation_frames = []
        
        for frame in range(frames):
            frame_data = {}
            
            phase = (frame / frames) * 2 * math.pi
            
            # Movimientos más amplios para correr
            leg_angle = math.sin(phase) * 70
            frame_data["right_leg"] = {"angle_x": leg_angle, "angle_y": 0, "angle_z": 0}
            frame_data["left_leg"] = {"angle_x": -leg_angle, "angle_y": 0, "angle_z": 0}
            
            arm_angle = math.sin(phase + math.pi) * 40
            frame_data["right_arm"] = {"angle_x": arm_angle, "angle_y": 0, "angle_z": 0}
            frame_data["left_arm"] = {"angle_x": -arm_angle, "angle_y": 0, "angle_z": 0}
            
            # Más movimiento del cuerpo
            body_movement = math.sin(phase * 2) * 8
            frame_data["body"] = {"angle_x": body_movement, "angle_y": 0, "angle_z": 0}
            
            # Bends más pronunciados
            knee_bend = abs(math.sin(phase)) * 45
            frame_data["bend_right_leg"] = {"angle_x": knee_bend, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_leg"] = {"angle_x": knee_bend, "angle_y": 0, "angle_z": 0}
            
            elbow_bend = abs(math.sin(phase + math.pi)) * 25
            frame_data["bend_right_arm"] = {"angle_x": elbow_bend, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_arm"] = {"angle_x": elbow_bend, "angle_y": 0, "angle_z": 0}
            
            final_frame = self.apply_hierarchical_transformations(frame_data)
            animation_frames.append(final_frame)
        
        return animation_frames
    
    def apply_hierarchical_transformations(self, frame_data: Dict) -> Dict:
        """Aplica transformaciones jerárquicas para que las conexiones sigan el movimiento"""
        # Obtener estructura base del esqueleto
        base_structure = {}
        for name, point in self.skeleton.points.items():
            base_structure[name] = {
                "coords": [point.x, point.y, point.z],
                "angle_x": 0, "angle_y": 0, "angle_z": 0,
                "type": point.point_type
            }
        
        # Aplicar rotaciones y calcular nuevas posiciones
        transformed_frame = {}
        
        # Definir jerarquía de transformaciones
        hierarchy = {
            "body": ["head", "right_arm", "left_arm", "right_leg", "left_leg"],
            "right_arm": ["bend_right_arm", "right_hand"],
            "left_arm": ["bend_left_arm", "left_hand"],
            "right_leg": ["bend_right_leg", "right_foot"],
            "left_leg": ["bend_left_leg", "left_foot"]
        }
        
        # Procesar cada punto
        for name, data in base_structure.items():
            transformed_frame[name] = {
                "coords": data["coords"].copy(),
                "angle_x": frame_data.get(name, {}).get("angle_x", 0),
                "angle_y": frame_data.get(name, {}).get("angle_y", 0),
                "angle_z": frame_data.get(name, {}).get("angle_z", 0),
                "type": data["type"]
            }
        
        # Aplicar transformaciones jerárquicas
        def transform_children(parent_name: str, parent_coords: List[float], 
                             parent_rotation: Dict[str, float]):
            if parent_name not in hierarchy:
                return
            
            for child_name in hierarchy[parent_name]:
                if child_name in transformed_frame:
                    # Obtener rotación del padre
                    parent_angles = [
                        parent_rotation.get("angle_x", 0),
                        parent_rotation.get("angle_y", 0),
                        parent_rotation.get("angle_z", 0)
                    ]
                    
                    # Aplicar rotación del padre a la posición del hijo
                    if any(angle != 0 for angle in parent_angles):
                        new_coords = self.apply_rotation_to_point(
                            transformed_frame[child_name]["coords"],
                            parent_coords,
                            parent_angles[0], parent_angles[1], parent_angles[2]
                        )
                        transformed_frame[child_name]["coords"] = new_coords
                    
                    # Recursivamente transformar los hijos del hijo
                    child_rotation = {
                        "angle_x": transformed_frame[child_name]["angle_x"],
                        "angle_y": transformed_frame[child_name]["angle_y"],
                        "angle_z": transformed_frame[child_name]["angle_z"]
                    }
                    transform_children(child_name, transformed_frame[child_name]["coords"], child_rotation)
        
        # Comenzar transformaciones desde el cuerpo
        if "body" in transformed_frame:
            body_rotation = {
                "angle_x": transformed_frame["body"]["angle_x"],
                "angle_y": transformed_frame["body"]["angle_y"],
                "angle_z": transformed_frame["body"]["angle_z"]
            }
            transform_children("body", transformed_frame["body"]["coords"], body_rotation)
        
        return transformed_frame
    
    def generate_animation(self, animation_type: str) -> List[Dict]:
        """Genera animación según el tipo"""
        if animation_type.lower() == "caminar":
            return self.generate_walking_animation()
        elif animation_type.lower() == "correr":
            return self.generate_running_animation()
        elif animation_type.lower() == "saltar":
            return self.generate_jumping_animation()
        elif animation_type.lower() == "bailar":
            return self.generate_dancing_animation()
        else:
            return self.generate_walking_animation()  # Por defecto
    
    def generate_jumping_animation(self, frames: int = 40) -> List[Dict]:
        """Genera animación de saltar con movimiento jerárquico"""
        animation_frames = []
        
        for frame in range(frames):
            frame_data = {}
            
            # Dividir en fases: preparación, salto, caída
            if frame < frames // 3:  # Preparación
                crouch_amount = (frame / (frames // 3)) * 30
                frame_data["right_leg"] = {"angle_x": crouch_amount, "angle_y": 0, "angle_z": 0}
                frame_data["left_leg"] = {"angle_x": crouch_amount, "angle_y": 0, "angle_z": 0}
                frame_data["right_arm"] = {"angle_x": -crouch_amount, "angle_y": 0, "angle_z": 0}
                frame_data["left_arm"] = {"angle_x": -crouch_amount, "angle_y": 0, "angle_z": 0}
                
                # Bends durante preparación
                frame_data["bend_right_leg"] = {"angle_x": crouch_amount * 1.5, "angle_y": 0, "angle_z": 0}
                frame_data["bend_left_leg"] = {"angle_x": crouch_amount * 1.5, "angle_y": 0, "angle_z": 0}
                
            elif frame < 2 * frames // 3:  # Salto
                jump_phase = (frame - frames // 3) / (frames // 3)
                extension = 60 * (1 - jump_phase)
                frame_data["right_leg"] = {"angle_x": -extension, "angle_y": 0, "angle_z": 0}
                frame_data["left_leg"] = {"angle_x": -extension, "angle_y": 0, "angle_z": 0}
                frame_data["right_arm"] = {"angle_x": extension, "angle_y": 0, "angle_z": 0}
                frame_data["left_arm"] = {"angle_x": extension, "angle_y": 0, "angle_z": 0}
                
                # Elevación del cuerpo
                frame_data["body"] = {"angle_x": 0, "angle_y": 0, "angle_z": 0, "pos_z": jump_phase * 5}
                
            else:  # Caída
                land_phase = (frame - 2 * frames // 3) / (frames // 3)
                landing = land_phase * 20
                frame_data["right_leg"] = {"angle_x": landing, "angle_y": 0, "angle_z": 0}
                frame_data["left_leg"] = {"angle_x": landing, "angle_y": 0, "angle_z": 0}
                frame_data["right_arm"] = {"angle_x": -landing, "angle_y": 0, "angle_z": 0}
                frame_data["left_arm"] = {"angle_x": -landing, "angle_y": 0, "angle_z": 0}
                
                # Descenso del cuerpo
                frame_data["body"] = {"angle_x": 0, "angle_y": 0, "angle_z": 0, "pos_z": (1 - land_phase) * 5}
            
            final_frame = self.apply_hierarchical_transformations(frame_data)
            animation_frames.append(final_frame)
        
        return animation_frames
    
    def generate_dancing_animation(self, frames: int = 60) -> List[Dict]:
        """Genera animación de baile con movimiento jerárquico"""
        animation_frames = []
        
        for frame in range(frames):
            frame_data = {}
            
            phase = (frame / frames) * 4 * math.pi  # Más ciclos para el baile
            
            # Movimientos de baile más complejos
            leg_dance = math.sin(phase) * 30 + math.cos(phase * 1.5) * 15
            frame_data["right_leg"] = {"angle_x": leg_dance, "angle_y": math.sin(phase * 0.7) * 20, "angle_z": 0}
            frame_data["left_leg"] = {"angle_x": -leg_dance, "angle_y": math.cos(phase * 0.7) * 20, "angle_z": 0}
            
            arm_dance = math.cos(phase * 1.2) * 50
            frame_data["right_arm"] = {"angle_x": arm_dance, "angle_y": math.sin(phase * 0.8) * 30, "angle_z": math.cos(phase) * 20}
            frame_data["left_arm"] = {"angle_x": -arm_dance, "angle_y": math.cos(phase * 0.8) * 30, "angle_z": math.sin(phase) * 20}
            
            # Movimiento del cuerpo
            body_dance = math.sin(phase * 0.5) * 10
            frame_data["body"] = {"angle_x": 0, "angle_y": body_dance, "angle_z": math.cos(phase * 0.3) * 5}
            
            # Bends que siguen el ritmo
            frame_data["bend_right_arm"] = {"angle_x": abs(math.sin(phase * 1.5)) * 30, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_arm"] = {"angle_x": abs(math.cos(phase * 1.5)) * 30, "angle_y": 0, "angle_z": 0}
            frame_data["bend_right_leg"] = {"angle_x": abs(math.cos(phase * 0.8)) * 20, "angle_y": 0, "angle_z": 0}
            frame_data["bend_left_leg"] = {"angle_x": abs(math.sin(phase * 0.8)) * 20, "angle_y": 0, "angle_z": 0}
            
            final_frame = self.apply_hierarchical_transformations(frame_data)
            animation_frames.append(final_frame)
        
        return animation_frames
