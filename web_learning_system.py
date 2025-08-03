#!/usr/bin/env python3
"""
Sistema de aprendizaje web para animaciones
"""

import json
import os
import requests
import numpy as np
from typing import Dict, List, Any, Optional
from dataclasses import dataclass
import time

@dataclass
class AnimationKnowledge:
    """Conocimiento sobre una animación específica"""
    name: str
    description: str
    key_movements: List[str]
    technical_parameters: Dict[str, float]
    source: str
    confidence: float

class WebAnimationLearner:
    """Sistema de aprendizaje de animaciones desde información web"""
    
    def __init__(self):
        self.knowledge_base = self.load_default_knowledge()
        self.learned_patterns = {}
        self.feedback_history = []
    
    def load_default_knowledge(self) -> Dict[str, AnimationKnowledge]:
        """Carga conocimiento base sobre animaciones"""
        knowledge = {}
        
        # Conocimiento sobre caminar
        knowledge["caminar"] = AnimationKnowledge(
            name="caminar",
            description="Movimiento cíclico de locomoción bípeda",
            key_movements=["alternancia_piernas", "balanceo_brazos", "movimiento_cadera"],
            technical_parameters={
                "leg_amplitude": 45,
                "arm_amplitude": 25,
                "body_bounce": 3,
                "cycle_duration": 1.5,
                "phase_offset": 180
            },
            source="animation_database",
            confidence=0.9
        )
        
        # Conocimiento sobre correr
        knowledge["correr"] = AnimationKnowledge(
            name="correr",
            description="Movimiento rápido de locomoción con fase aérea",
            key_movements=["impulso_piernas", "balanceo_brazos_amplio", "inclinacion_cuerpo"],
            technical_parameters={
                "leg_amplitude": 70,
                "arm_amplitude": 40,
                "body_bounce": 8,
                "cycle_duration": 0.8,
                "phase_offset": 180,
                "body_lean": 10
            },
            source="animation_database",
            confidence=0.9
        )
        
        # Conocimiento sobre saltar
        knowledge["saltar"] = AnimationKnowledge(
            name="saltar",
            description="Movimiento vertical con preparación y aterrizaje",
            key_movements=["preparacion", "impulso", "vuelo", "aterrizaje"],
            technical_parameters={
                "leg_amplitude": 90,
                "arm_amplitude": 60,
                "body_bounce": 15,
                "cycle_duration": 1.2,
                "preparation_frames": 8,
                "flight_frames": 6,
                "landing_frames": 8
            },
            source="animation_database",
            confidence=0.9
        )
        
        # Conocimiento sobre bailar
        knowledge["bailar"] = AnimationKnowledge(
            name="bailar",
            description="Movimiento rítmico con variaciones creativas",
            key_movements=["ritmo", "variacion", "expresion", "coordinacion"],
            technical_parameters={
                "leg_amplitude": 30,
                "arm_amplitude": 50,
                "body_bounce": 10,
                "cycle_duration": 2.0,
                "rhythm_variation": 0.3,
                "creative_factor": 0.8
            },
            source="animation_database",
            confidence=0.8
        )
        
        return knowledge
    
    def search_animation_info(self, action: str) -> List[Dict[str, Any]]:
        """Busca información sobre una acción específica"""
        action_lower = action.lower().strip()
        results = []
        
        if action_lower in self.knowledge_base:
            knowledge = self.knowledge_base[action_lower]
            results.append({
                "source": knowledge.source,
                "confidence": knowledge.confidence,
                "data": {
                    "description": knowledge.description,
                    "technical_data": knowledge.technical_parameters,
                    "key_movements": knowledge.key_movements
                }
            })
        
        return results
    
    def generate_keyframes_from_data(self, data: Dict[str, float], action: str, frames: int = 50) -> Dict[str, Any]:
        """Genera keyframes basados en datos técnicos"""
        keyframes = {}
        
        # Extraer parámetros técnicos
        leg_amp = data.get("leg_amplitude", 45)
        arm_amp = data.get("arm_amplitude", 25)
        body_bounce = data.get("body_bounce", 3)
        cycle_duration = data.get("cycle_duration", 1.5)
        phase_offset = data.get("phase_offset", 180)
        
        for frame in range(frames + 1):
            t = frame / frames
            frame_data = {}
            
            # Generar movimientos para cada parte del esqueleto
            parts = ["right_leg", "left_leg", "right_arm", "left_arm", "body", "head", 
                    "bend_right_leg", "bend_left_leg", "bend_right_arm", "bend_left_arm"]
            
            for part in parts:
                frame_data[part] = {
                    "angle_x": 0,
                    "angle_y": 0,
                    "angle_z": 0
                }
                
                # Aplicar movimientos específicos según el tipo de animación
                if action.lower() == "caminar":
                    if "right_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * np.sin(2 * np.pi * t) * -1
                    elif "left_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * np.sin(2 * np.pi * t)
                    elif "right_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(2 * np.pi * t + np.pi)
                    elif "left_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(2 * np.pi * t)
                    elif "body" in part:
                        frame_data[part]["pos_y"] = body_bounce * np.sin(4 * np.pi * t) * -0.1
                
                elif action.lower() == "correr":
                    if "right_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * np.sin(4 * np.pi * t) * -1
                    elif "left_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * np.sin(4 * np.pi * t + np.pi)
                    elif "right_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(4 * np.pi * t + np.pi)
                    elif "left_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(4 * np.pi * t)
                    elif "body" in part:
                        frame_data[part]["pos_y"] = body_bounce * np.sin(8 * np.pi * t) * -0.1
                        frame_data[part]["angle_x"] = 5  # Inclinación hacia adelante
                
                elif action.lower() == "saltar":
                    jump_phase = self.get_jump_phase(t)
                    if jump_phase == "preparation":
                        if "leg" in part:
                            frame_data[part]["angle_x"] = -30  # Flexión de piernas
                        elif "arm" in part:
                            frame_data[part]["angle_x"] = -20  # Brazos hacia atrás
                    elif jump_phase == "impulse":
                        if "leg" in part:
                            frame_data[part]["angle_x"] = 45  # Extensión de piernas
                        elif "arm" in part:
                            frame_data[part]["angle_x"] = 60  # Brazos hacia arriba
                    elif jump_phase == "flight":
                        if "leg" in part:
                            frame_data[part]["angle_x"] = 20  # Piernas flexionadas
                        elif "arm" in part:
                            frame_data[part]["angle_x"] = 30  # Brazos extendidos
                        elif "body" in part:
                            frame_data[part]["pos_y"] = body_bounce * 0.5  # Altura máxima
                    elif jump_phase == "landing":
                        if "leg" in part:
                            frame_data[part]["angle_x"] = -20  # Absorción del impacto
                        elif "arm" in part:
                            frame_data[part]["angle_x"] = 10  # Brazos para balance
                
                elif action.lower() == "bailar":
                    # Movimiento de baile más complejo y variado
                    rhythm_factor = np.sin(2 * np.pi * t * 2)  # Ritmo más rápido
                    if "right_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * rhythm_factor * 0.5
                        frame_data[part]["angle_z"] = 15 * np.sin(4 * np.pi * t)
                    elif "left_leg" in part:
                        frame_data[part]["angle_x"] = leg_amp * rhythm_factor * -0.5
                        frame_data[part]["angle_z"] = -15 * np.sin(4 * np.pi * t)
                    elif "right_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(3 * np.pi * t)
                        frame_data[part]["angle_y"] = 30 * np.sin(2 * np.pi * t)
                    elif "left_arm" in part:
                        frame_data[part]["angle_x"] = arm_amp * np.sin(3 * np.pi * t + np.pi/2)
                        frame_data[part]["angle_y"] = -30 * np.sin(2 * np.pi * t + np.pi/2)
                    elif "body" in part:
                        frame_data[part]["angle_y"] = 10 * np.sin(4 * np.pi * t)
                        frame_data[part]["pos_y"] = body_bounce * np.sin(6 * np.pi * t) * -0.1
            
            keyframes[str(frame)] = frame_data
        
        return keyframes
    
    def get_jump_phase(self, t: float) -> str:
        """Determina la fase del salto basada en el tiempo"""
        if t < 0.25:
            return "preparation"
        elif t < 0.4:
            return "impulse"
        elif t < 0.7:
            return "flight"
        else:
            return "landing"
    
    def process_feedback(self, action: str, feedback: str, animation_data: Dict[str, Any]) -> float:
        """Procesa el feedback del usuario y ajusta el aprendizaje"""
        feedback_entry = {
            "action": action,
            "feedback": feedback.lower(),
            "timestamp": time.time(),
            "animation_data": animation_data
        }
        
        self.feedback_history.append(feedback_entry)
        
        # Ajustar parámetros basado en feedback
        if action.lower() in self.knowledge_base:
            knowledge = self.knowledge_base[action.lower()]
            
            if "mal" in feedback.lower() or "bad" in feedback.lower():
                # Reducir confianza y ajustar parámetros
                knowledge.confidence *= 0.9
                self.adjust_parameters_negative(knowledge)
            elif "ok" in feedback.lower() or "bien" in feedback.lower():
                # Aumentar confianza
                knowledge.confidence = min(1.0, knowledge.confidence * 1.05)
            
            return knowledge.confidence
        
        return 0.5
    
    def adjust_parameters_negative(self, knowledge: AnimationKnowledge):
        """Ajusta parámetros cuando el feedback es negativo"""
        # Reducir amplitudes ligeramente
        if "leg_amplitude" in knowledge.technical_parameters:
            knowledge.technical_parameters["leg_amplitude"] *= 0.95
        if "arm_amplitude" in knowledge.technical_parameters:
            knowledge.technical_parameters["arm_amplitude"] *= 0.95
        if "body_bounce" in knowledge.technical_parameters:
            knowledge.technical_parameters["body_bounce"] *= 0.9
    
    def get_learning_statistics(self) -> Dict[str, Any]:
        """Obtiene estadísticas del aprendizaje"""
        stats = {
            "total_feedback": len(self.feedback_history),
            "positive_feedback": 0,
            "negative_feedback": 0,
            "actions_learned": list(self.knowledge_base.keys()),
            "average_confidence": 0.0
        }
        
        for feedback in self.feedback_history:
            if "ok" in feedback["feedback"] or "bien" in feedback["feedback"]:
                stats["positive_feedback"] += 1
            elif "mal" in feedback["feedback"] or "bad" in feedback["feedback"]:
                stats["negative_feedback"] += 1
        
        if self.knowledge_base:
            total_confidence = sum(k.confidence for k in self.knowledge_base.values())
            stats["average_confidence"] = total_confidence / len(self.knowledge_base)
        
        return stats
    
    def save_learning_data(self, filename: str = "web_learning_data.json"):
        """Guarda los datos de aprendizaje"""
        data = {
            "knowledge_base": {
                name: {
                    "name": k.name,
                    "description": k.description,
                    "key_movements": k.key_movements,
                    "technical_parameters": k.technical_parameters,
                    "source": k.source,
                    "confidence": k.confidence
                } for name, k in self.knowledge_base.items()
            },
            "feedback_history": self.feedback_history,
            "statistics": self.get_learning_statistics()
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    
    def load_learning_data(self, filename: str = "web_learning_data.json"):
        """Carga los datos de aprendizaje"""
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Cargar base de conocimientos
            self.knowledge_base = {}
            for name, k_data in data.get("knowledge_base", {}).items():
                self.knowledge_base[name] = AnimationKnowledge(
                    name=k_data["name"],
                    description=k_data["description"],
                    key_movements=k_data["key_movements"],
                    technical_parameters=k_data["technical_parameters"],
                    source=k_data["source"],
                    confidence=k_data["confidence"]
                )
            
            # Cargar historial de feedback
            self.feedback_history = data.get("feedback_history", [])

class ReinforcementLearningAnimator:
    """Sistema completo de aprendizaje por refuerzo para animaciones"""
    
    def __init__(self):
        self.web_learner = WebAnimationLearner()
        self.success_rates = {}
        self.improvement_suggestions = {}
    
    def process_command(self, command: str) -> Dict[str, Any]:
        """Procesa un comando y genera animación"""
        # Buscar información sobre el comando
        web_results = self.web_learner.search_animation_info(command)
        
        if not web_results:
            return {
                "success": False,
                "message": f"No se encontró información para '{command}'",
                "suggestions": ["Intenta con: caminar, correr, saltar, bailar"]
            }
        
        # Generar keyframes
        data = web_results[0]["data"]["technical_data"]
        keyframes = self.web_learner.generate_keyframes_from_data(data, command, frames=30)
        
        return {
            "success": True,
            "message": f"Animación '{command}' generada exitosamente",
            "keyframes": keyframes,
            "confidence": web_results[0]["confidence"],
            "total_frames": len(keyframes)
        }
    
    def process_feedback(self, command: str, feedback: str) -> Dict[str, Any]:
        """Procesa feedback del usuario"""
        confidence = self.web_learner.process_feedback(command, feedback, {})
        
        # Actualizar tasa de éxito
        if command not in self.success_rates:
            self.success_rates[command] = []
        
        success = "ok" in feedback.lower() or "bien" in feedback.lower()
        self.success_rates[command].append(success)
        
        # Calcular tasa de éxito reciente
        recent_attempts = self.success_rates[command][-10:]  # Últimos 10 intentos
        success_rate = sum(recent_attempts) / len(recent_attempts)
        
        # Generar sugerencias de mejora
        suggestions = self.generate_improvement_suggestions(command, success_rate)
        
        return {
            "success_rate": success_rate,
            "confidence": confidence,
            "suggestions": suggestions,
            "total_attempts": len(self.success_rates[command])
        }
    
    def generate_improvement_suggestions(self, command: str, success_rate: float) -> List[str]:
        """Genera sugerencias de mejora basadas en la tasa de éxito"""
        suggestions = []
        
        if success_rate < 0.3:
            suggestions.extend([
                f"La animación '{command}' necesita mejoras significativas",
                "Considera ajustar la amplitud de los movimientos",
                "Revisa la sincronización entre extremidades",
                "Prueba con una velocidad diferente"
            ])
        elif success_rate < 0.7:
            suggestions.extend([
                f"La animación '{command}' está mejorando",
                "Ajusta detalles finos del movimiento",
                "Experimenta con variaciones sutiles",
                "Considera el feedback específico del usuario"
            ])
        else:
            suggestions.extend([
                f"¡Excelente! La animación '{command}' está bien aprendida",
                "Puedes experimentar con variaciones creativas",
                "Intenta combinar con otros movimientos",
                "El patrón está listo para uso en producción"
            ])
        
        return suggestions
    
    def get_learning_report(self) -> Dict[str, Any]:
        """Genera un reporte completo del aprendizaje"""
        stats = self.web_learner.get_learning_statistics()
        
        report = {
            "general_stats": stats,
            "success_rates": {},
            "best_learned": [],
            "needs_improvement": []
        }
        
        # Calcular tasas de éxito por comando
        for command, attempts in self.success_rates.items():
            if attempts:
                success_rate = sum(attempts) / len(attempts)
                report["success_rates"][command] = {
                    "rate": success_rate,
                    "attempts": len(attempts),
                    "recent_performance": sum(attempts[-5:]) / min(5, len(attempts))
                }
                
                if success_rate >= 0.8:
                    report["best_learned"].append(command)
                elif success_rate < 0.5:
                    report["needs_improvement"].append(command)
        
        return report
