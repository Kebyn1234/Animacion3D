#!/usr/bin/env python3
"""
Sistema de aprendizaje con IA para animaciones
"""

import json
import os
import random
from typing import Dict, List, Any
from .animation_generator import AnimationGenerator

class LearningSystem:
    """Sistema de aprendizaje automático para animaciones"""
    
    def __init__(self):
        self.learning_data = {}
        self.patterns = {}
        self.feedback_history = []
        
    def analyze_animation(self, animation_frames: List[Dict], animation_type: str) -> Dict:
        """Analiza una animación y extrae patrones"""
        analysis = {
            "type": animation_type,
            "frame_count": len(animation_frames),
            "patterns": {},
            "quality_score": 0.0
        }
        
        # Analizar patrones de movimiento
        for part in ["right_leg", "left_leg", "right_arm", "left_arm", "body"]:
            part_movements = []
            for frame in animation_frames:
                if part in frame:
                    part_movements.append(frame[part])
            
            if part_movements:
                analysis["patterns"][part] = self.extract_movement_pattern(part_movements)
        
        # Calcular puntuación de calidad
        analysis["quality_score"] = self.calculate_quality_score(animation_frames)
        
        return analysis
    
    def extract_movement_pattern(self, movements: List[Dict]) -> Dict:
        """Extrae patrones de una secuencia de movimientos"""
        if not movements:
            return {}
        
        # Calcular estadísticas básicas
        angles_x = [m.get("angle_x", 0) for m in movements]
        angles_y = [m.get("angle_y", 0) for m in movements]
        angles_z = [m.get("angle_z", 0) for m in movements]
        
        pattern = {
            "range_x": max(angles_x) - min(angles_x) if angles_x else 0,
            "range_y": max(angles_y) - min(angles_y) if angles_y else 0,
            "range_z": max(angles_z) - min(angles_z) if angles_z else 0,
            "avg_x": sum(angles_x) / len(angles_x) if angles_x else 0,
            "avg_y": sum(angles_y) / len(angles_y) if angles_y else 0,
            "avg_z": sum(angles_z) / len(angles_z) if angles_z else 0,
            "smoothness": self.calculate_smoothness(angles_x + angles_y + angles_z)
        }
        
        return pattern
    
    def calculate_smoothness(self, values: List[float]) -> float:
        """Calcula la suavidad de una secuencia de valores"""
        if len(values) < 2:
            return 1.0
        
        differences = [abs(values[i+1] - values[i]) for i in range(len(values)-1)]
        avg_difference = sum(differences) / len(differences)
        
        # Normalizar (valores más bajos = más suave)
        smoothness = max(0, 1 - (avg_difference / 100))
        return smoothness
    
    def calculate_quality_score(self, animation_frames: List[Dict]) -> float:
        """Calcula una puntuación de calidad para la animación"""
        if not animation_frames:
            return 0.0
        
        score = 0.0
        factors = []
        
        # Factor 1: Consistencia temporal
        consistency = self.measure_temporal_consistency(animation_frames)
        factors.append(consistency * 0.3)
        
        # Factor 2: Realismo de movimientos
        realism = self.measure_movement_realism(animation_frames)
        factors.append(realism * 0.4)
        
        # Factor 3: Fluidez
        fluidity = self.measure_fluidity(animation_frames)
        factors.append(fluidity * 0.3)
        
        score = sum(factors)
        return min(1.0, max(0.0, score))
    
    def measure_temporal_consistency(self, frames: List[Dict]) -> float:
        """Mide la consistencia temporal de la animación"""
        if len(frames) < 3:
            return 0.5
        
        consistency_scores = []
        
        for part in ["right_leg", "left_leg", "right_arm", "left_arm"]:
            part_angles = []
            for frame in frames:
                if part in frame:
                    angle = frame[part].get("angle_x", 0)
                    part_angles.append(angle)
            
            if len(part_angles) >= 3:
                # Verificar que no haya cambios bruscos
                smooth_changes = 0
                for i in range(1, len(part_angles)-1):
                    change1 = abs(part_angles[i] - part_angles[i-1])
                    change2 = abs(part_angles[i+1] - part_angles[i])
                    if change1 < 30 and change2 < 30:  # Cambios menores a 30 grados
                        smooth_changes += 1
                
                consistency = smooth_changes / (len(part_angles) - 2)
                consistency_scores.append(consistency)
        
        return sum(consistency_scores) / len(consistency_scores) if consistency_scores else 0.5
    
    def measure_movement_realism(self, frames: List[Dict]) -> float:
        """Mide el realismo de los movimientos"""
        realism_score = 0.0
        checks = 0
        
        for frame in frames:
            # Verificar que las piernas se muevan de forma opuesta (caminar)
            if "right_leg" in frame and "left_leg" in frame:
                right_angle = frame["right_leg"].get("angle_x", 0)
                left_angle = frame["left_leg"].get("angle_x", 0)
                
                # Movimiento opuesto es más realista
                if (right_angle > 0 and left_angle < 0) or (right_angle < 0 and left_angle > 0):
                    realism_score += 1
                checks += 1
            
            # Verificar que los brazos se muevan de forma opuesta a las piernas
            if "right_arm" in frame and "left_arm" in frame:
                right_arm = frame["right_arm"].get("angle_x", 0)
                left_arm = frame["left_arm"].get("angle_x", 0)
                
                if (right_arm > 0 and left_arm < 0) or (right_arm < 0 and left_arm > 0):
                    realism_score += 1
                checks += 1
        
        return realism_score / checks if checks > 0 else 0.5
    
    def measure_fluidity(self, frames: List[Dict]) -> float:
        """Mide la fluidez de la animación"""
        if len(frames) < 2:
            return 0.5
        
        fluidity_scores = []
        
        for part in ["right_leg", "left_leg", "right_arm", "left_arm", "body"]:
            angles = []
            for frame in frames:
                if part in frame:
                    angle = frame[part].get("angle_x", 0)
                    angles.append(angle)
            
            if len(angles) >= 2:
                # Calcular variaciones suaves
                variations = [abs(angles[i+1] - angles[i]) for i in range(len(angles)-1)]
                avg_variation = sum(variations) / len(variations)
                
                # Fluidez inversa a la variación promedio
                fluidity = max(0, 1 - (avg_variation / 50))
                fluidity_scores.append(fluidity)
        
        return sum(fluidity_scores) / len(fluidity_scores) if fluidity_scores else 0.5
    
    def learn_from_feedback(self, animation_analysis: Dict, user_rating: float):
        """Aprende de la retroalimentación del usuario"""
        feedback_entry = {
            "analysis": animation_analysis,
            "user_rating": user_rating,
            "timestamp": self.get_timestamp()
        }
        
        self.feedback_history.append(feedback_entry)
        
        # Actualizar patrones basados en feedback positivo
        if user_rating >= 0.7:  # Feedback positivo
            animation_type = animation_analysis.get("type", "unknown")
            if animation_type not in self.patterns:
                self.patterns[animation_type] = []
            
            self.patterns[animation_type].append(animation_analysis["patterns"])
    
    def get_timestamp(self) -> str:
        """Obtiene timestamp actual"""
        import datetime
        return datetime.datetime.now().isoformat()
    
    def suggest_improvements(self, animation_analysis: Dict) -> List[str]:
        """Sugiere mejoras basadas en el análisis"""
        suggestions = []
        
        quality_score = animation_analysis.get("quality_score", 0)
        
        if quality_score < 0.5:
            suggestions.append("🔧 Considera suavizar las transiciones entre frames")
            suggestions.append("⚖️ Verifica que los movimientos sean balanceados")
        
        if quality_score < 0.3:
            suggestions.append("🎯 Los movimientos parecen muy bruscos")
            suggestions.append("🔄 Intenta crear patrones más cíclicos")
        
        # Sugerencias específicas por parte del cuerpo
        patterns = animation_analysis.get("patterns", {})
        
        for part, pattern in patterns.items():
            if pattern.get("smoothness", 1) < 0.5:
                suggestions.append(f"🦴 {part}: Movimiento muy abrupto, suavizar transiciones")
            
            if pattern.get("range_x", 0) > 90:
                suggestions.append(f"🦴 {part}: Rango de movimiento muy amplio, considerar reducir")
        
        if not suggestions:
            suggestions.append("✅ La animación se ve bien, ¡buen trabajo!")
        
        return suggestions
    
    def save_learning_data(self, filename: str = "ai_learning_data.json"):
        """Guarda los datos de aprendizaje"""
        learning_data = {
            "patterns": self.patterns,
            "feedback_history": self.feedback_history[-100:],  # Últimos 100 feedbacks
            "version": "1.0"
        }
        
        os.makedirs("ai_models", exist_ok=True)
        filepath = os.path.join("ai_models", filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(learning_data, f, indent=4, ensure_ascii=False)
    
    def load_learning_data(self, filename: str = "ai_learning_data.json"):
        """Carga los datos de aprendizaje"""
        filepath = os.path.join("ai_models", filename)
        
        if os.path.exists(filepath):
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    learning_data = json.load(f)
                
                self.patterns = learning_data.get("patterns", {})
                self.feedback_history = learning_data.get("feedback_history", [])
                
                return True
            except Exception as e:
                print(f"Error al cargar datos de aprendizaje: {e}")
                return False
        
        return False
