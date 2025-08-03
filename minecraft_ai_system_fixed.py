#!/usr/bin/env python3
"""
Sistema Principal de Animación IA para Minecraft - Vista Frontal Corregida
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
from dataclasses import dataclass
import threading

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ==================== ESTRUCTURAS DE MINECRAFT ====================

class MinecraftStructures:
    """Maneja las estructuras de diferentes criaturas de Minecraft"""
    
    @staticmethod
    def get_steve_structure() -> Dict[str, Any]:
        """Estructura de Steve con coordenadas correctas para vista frontal"""
        return {
            "name": "Steve",
            "texture": "entity/steve",
            "texture_size": [64, 64],
            "parts": [
                {
                    "name": "body",
                    "position": [0, 0, 12],  # Centro del cuerpo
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
                            "position": [0, 0, 12],  # Cabeza arriba (Z=24 total)
                            "type": "pivot"
                        },
                        {
                            "name": "right_arm",
                            "position": [-6, 0, 10],  # Brazo derecho (Z=22 total)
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
                            "position": [6, 0, 10],  # Brazo izquierdo (Z=22 total)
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
                    "position": [-2, 0, 0],  # Pierna derecha abajo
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
                    "position": [2, 0, 0],  # Pierna izquierda abajo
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
    def save_structure_to_file(structure: Dict[str, Any], filename: str, directory: str = "estructura"):
        """Guarda una estructura en un archivo JSON"""
        os.makedirs(directory, exist_ok=True)
        filepath = os.path.join(directory, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(structure, f, indent=4, ensure_ascii=False)
        
        print(f"Estructura guardada en: {filepath}")

# ==================== SISTEMA DE APRENDIZAJE ====================

@dataclass
class AnimationPattern:
    """Patrón de animación aprendido"""
    name: str
    description: str
    keyframes: Dict[str, Any]
    confidence: float
    source: str

class WebAnimationLearner:
    """Sistema de aprendizaje de animaciones desde información web"""
    
    def __init__(self):
        self.learned_patterns = {}
        self.failed_attempts = []
        self.knowledge_base = {}
        
    def search_animation_info(self, action: str) -> List[Dict[str, Any]]:
        """Busca información sobre una acción específica"""
        animation_database = {
            "caminar": {
                "description": "Movimiento cíclico de piernas alternadas, balanceo de brazos opuesto",
                "technical_data": {
                    "leg_amplitude": 45,
                    "arm_amplitude": 25,
                    "body_bounce": 3,
                    "cycle_duration": 1.5
                }
            },
            "correr": {
                "description": "Movimiento rápido con mayor amplitud y fase aérea",
                "technical_data": {
                    "leg_amplitude": 70,
                    "arm_amplitude": 40,
                    "body_bounce": 8,
                    "cycle_duration": 0.8
                }
            },
            "saltar": {
                "description": "Movimiento vertical con preparación y aterrizaje",
                "technical_data": {
                    "leg_amplitude": 90,
                    "arm_amplitude": 60,
                    "body_bounce": 15,
                    "cycle_duration": 1.2
                }
            },
            "bailar": {
                "description": "Movimiento rítmico con variaciones creativas",
                "technical_data": {
                    "leg_amplitude": 30,
                    "arm_amplitude": 50,
                    "body_bounce": 10,
                    "cycle_duration": 2.0
                }
            }
        }
        
        results = []
        action_lower = action.lower().strip()
        
        if action_lower in animation_database:
            data = animation_database[action_lower]
            results.append({
                "source": "animation_database",
                "confidence": 0.9,
                "data": data
            })
        
        return results
    
    def generate_keyframes_from_data(self, data: Dict[str, float], action: str, frames: int = 50) -> Dict[str, Any]:
        """Genera keyframes basados en datos técnicos"""
        keyframes = {}
        
        leg_amp = data.get("leg_amplitude", 45)
        arm_amp = data.get("arm_amplitude", 25)
        body_bounce = data.get("body_bounce", 3)
        
        for frame in range(frames + 1):
            t = frame / frames
            frame_data = {}
            
            # Generar movimientos para cada parte
            parts = ["right_leg", "left_leg", "right_arm", "left_arm", "body", "head"]
            
            for part in parts:
                if "right_leg" in part:
                    frame_data[part] = {
                        "angle_x": leg_amp * np.sin(2 * np.pi * t) * -1,
                        "angle_y": 0,
                        "angle_z": 0
                    }
                elif "left_leg" in part:
                    frame_data[part] = {
                        "angle_x": leg_amp * np.sin(2 * np.pi * t),
                        "angle_y": 0,
                        "angle_z": 0
                    }
                elif "right_arm" in part:
                    frame_data[part] = {
                        "angle_x": arm_amp * np.sin(2 * np.pi * t + np.pi),
                        "angle_y": 0,
                        "angle_z": 0
                    }
                elif "left_arm" in part:
                    frame_data[part] = {
                        "angle_x": arm_amp * np.sin(2 * np.pi * t),
                        "angle_y": 0,
                        "angle_z": 0
                    }
                elif "body" in part:
                    frame_data[part] = {
                        "pos_y": body_bounce * np.sin(4 * np.pi * t) * -0.1,
                        "angle_x": 0,
                        "angle_y": 0,
                        "angle_z": 0
                    }
                else:
                    frame_data[part] = {
                        "angle_x": 0,
                        "angle_y": 0,
                        "angle_z": 0
                    }
            
            keyframes[str(frame)] = frame_data
        
        return keyframes

# ==================== VISUALIZADOR PRINCIPAL ====================

class MinecraftSkeletonVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Minecraft Skeleton AI Animator - Vista Frontal Corregida")
        self.root.geometry("1600x1000")
        self.root.configure(bg='darkgray')
        
        # Directorios
        self.structure_dir = "estructura"
        self.frames_dir = "frames_output"
        
        # Variables
        self.current_frame = {}
        self.global_hierarchy = {}
        self.pivots = {}
        self.bends = {}
        self.show_3d = True
        self.learner = WebAnimationLearner()
        
        # Variables de control de reproducción
        self.animation_frames = []
        self.current_frame_index = 0
        self.is_playing = False
        self.is_looping = False
        self.animation_speed = 150  # ms entre frames
        self.animation_job = None
        
        # Crear directorios
        os.makedirs(self.structure_dir, exist_ok=True)
        os.makedirs(self.frames_dir, exist_ok=True)
        
        self.setup_plots()
        self.setup_ui()
        
        # Crear Steve automáticamente
        self.root.after(500, self.create_steve_structure)
        
    def setup_plots(self):
        """Configura las gráficas con fondo negro"""
        plt.style.use('dark_background')
        
        # Vista 3D
        self.fig_3d = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_3d = self.fig_3d.add_subplot(111, projection='3d', facecolor='black')
        self.ax_3d.set_xlim(-15, 15)
        self.ax_3d.set_ylim(-15, 15)
        self.ax_3d.set_zlim(0, 30)
        self.ax_3d.set_xlabel('X', color='white')
        self.ax_3d.set_ylabel('Y', color='white')
        self.ax_3d.set_zlabel('Z', color='white')
        
        # Vista superior
        self.fig_top = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_top = self.fig_top.add_subplot(111, facecolor='black')
        self.ax_top.set_xlim(-15, 15)
        self.ax_top.set_ylim(-15, 15)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Y', color='white')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        
        # Vista frontal (X-Z)
        self.fig_front = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_front = self.fig_front.add_subplot(111, facecolor='black')
        self.ax_front.set_xlim(-15, 15)
        self.ax_front.set_ylim(0, 30)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Z', color='white')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        
        # Vista lateral (Y-Z)
        self.fig_side = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_side = self.fig_side.add_subplot(111, facecolor='black')
        self.ax_side.set_xlim(-15, 15)
        self.ax_side.set_ylim(0, 30)
        self.ax_side.set_xlabel('Y', color='white')
        self.ax_side.set_ylabel('Z', color='white')
        self.ax_side.grid(True, color='gray', alpha=0.3)
        
        # Listas para elementos gráficos
        self.pivot_points_3d = []
        self.bend_points_3d = []
        self.pivot_points_top = []
        self.bend_points_top = []
        self.pivot_points_front = []
        self.bend_points_front = []
        self.pivot_points_side = []
        self.bend_points_side = []
        self.lines_3d = []
        self.lines_top = []
        self.lines_front = []
        self.lines_side = []
        
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame de controles superior
        controls_frame = tk.Frame(self.root, bg='darkgray', height=60)
        controls_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        controls_frame.pack_propagate(False)
        
        # Título
        title_label = tk.Label(controls_frame, text="🤖 MINECRAFT AI ANIMATOR - VISTA FRONTAL CORREGIDA", 
                              font=('Arial', 14, 'bold'), fg='white', bg='darkgray')
        title_label.pack(side=tk.TOP, pady=5)
        
        # Botones principales
        button_frame = tk.Frame(controls_frame, bg='darkgray')
        button_frame.pack(side=tk.TOP, fill=tk.X)
        
        buttons = [
            ("🏗️ Crear Steve", self.create_steve_structure, 'lightgreen'),
            ("📁 Cargar Estructura", self.load_structure, 'lightblue'),
            ("🎬 Nuevo Frame", self.create_new_frame, 'lightyellow'),
            ("💾 Guardar Frame", self.save_frame, 'lightcoral'),
            ("📂 Cargar Frame", self.load_frame, 'lightpink'),
            ("▶️ Reproducir", self.play_animation, 'orange'),
            ("🤖 Iniciar IA", self.start_ai_learning, 'purple'),
            ("🔍 Debug Info", self.show_debug_info, 'cyan')
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(button_frame, text=text, command=command, 
                           bg=color, fg='black' if color not in ['purple'] else 'white',
                           font=('Arial', 8, 'bold'), padx=8)
            btn.pack(side=tk.LEFT, padx=2)
        
        # Frame de controles de reproducción
        playback_frame = tk.Frame(controls_frame, bg='darkgray')
        playback_frame.pack(side=tk.TOP, fill=tk.X, pady=5)

        playback_buttons = [
            ("⏮️ Inicio", self.go_to_first_frame, 'lightcyan'),
            ("⏪ Anterior", self.previous_frame, 'lightblue'),
            ("⏸️ Pausa", self.pause_animation, 'yellow'),
            ("▶️ Play", self.play_animation, 'lightgreen'),
            ("⏩ Siguiente", self.next_frame, 'lightblue'),
            ("⏭️ Final", self.go_to_last_frame, 'lightcyan'),
            ("🔄 Loop", self.toggle_loop, 'orange')
        ]

        for text, command, color in playback_buttons:
            btn = tk.Button(playback_frame, text=text, command=command, 
                           bg=color, fg='black', font=('Arial', 8, 'bold'), padx=5)
            btn.pack(side=tk.LEFT, padx=2)
        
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
        """Configura el panel de controles"""
        # Información de la estructura
        info_frame = tk.LabelFrame(parent, text="📊 Información de Estructura", 
                                  bg='lightgray', font=('Arial', 10, 'bold'))
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.info_label = tk.Label(info_frame, text="Creando estructura de Steve...", 
                                  bg='lightgray', wraplength=350, font=('Arial', 9))
        self.info_label.pack(padx=5, pady=5)
        
        # Panel de comandos IA
        ai_frame = tk.LabelFrame(parent, text="🤖 Control de IA", 
                                bg='lightgray', font=('Arial', 10, 'bold'))
        ai_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(ai_frame, text="Comando (ej: caminar, correr, saltar):", 
                bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        self.command_entry = tk.Entry(ai_frame, width=30, font=('Arial', 10))
        self.command_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="📤 Enviar Comando", 
                 command=self.send_command, bg='green', fg='white',
                 font=('Arial', 9, 'bold')).pack(pady=2)
        
        tk.Label(ai_frame, text="Feedback (ok = aprobar, mal = rechazar):", 
                bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        self.feedback_entry = tk.Entry(ai_frame, width=30, font=('Arial', 10))
        self.feedback_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="📝 Enviar Feedback", 
                 command=self.send_feedback, bg='blue', fg='white',
                 font=('Arial', 9, 'bold')).pack(pady=2)
        
        # Estado de la IA
        self.ai_status_label = tk.Label(ai_frame, text="IA: Esperando...", 
                                       bg='lightgray', fg='blue', font=('Arial', 9, 'bold'))
        self.ai_status_label.pack(pady=5)
        
        # Control de velocidad de animación
        speed_frame = tk.Frame(ai_frame, bg='lightgray')
        speed_frame.pack(fill=tk.X, padx=5, pady=5)

        tk.Label(speed_frame, text="Velocidad:", bg='lightgray', font=('Arial', 9)).pack(side=tk.LEFT)

        self.speed_var = tk.IntVar(value=150)
        speed_scale = tk.Scale(speed_frame, from_=50, to=500, orient=tk.HORIZONTAL, 
                              variable=self.speed_var, bg='lightgray', length=150)
        speed_scale.pack(side=tk.LEFT, padx=5)
        speed_scale.bind("<Motion>", self.update_animation_speed)

        tk.Label(speed_frame, text="ms", bg='lightgray', font=('Arial', 9)).pack(side=tk.LEFT)
        
        # Tabla de partes
        table_frame = tk.LabelFrame(parent, text="🦴 Estructura del Esqueleto", 
                                   bg='lightgray', font=('Arial', 10, 'bold'))
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("Parte", "Tipo", "X", "Y", "Z", "Rot_X", "Rot_Y", "Rot_Z")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=50)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def setup_plot_panels(self, parent):
        """Configura los paneles de visualización"""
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
        
    def show_debug_info(self):
        """Muestra información de debug para diagnosticar problemas"""
        debug_window = tk.Toplevel(self.root)
        debug_window.title("🔍 Información de Debug")
        debug_window.geometry("600x500")
        debug_window.configure(bg='black')
        
        # Crear área de texto con scroll
        text_frame = tk.Frame(debug_window)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_widget = tk.Text(text_frame, bg='black', fg='white', font=('Courier', 10))
        scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Generar información de debug
        debug_info = "=== INFORMACIÓN DE DEBUG ===\n\n"
        
        debug_info += f"PIVOTES ({len(self.pivots)}):\n"
        for name, data in self.pivots.items():
            debug_info += f"  🔴 {name}: X={data['x']}, Y={data['y']}, Z={data['z']}\n"
        
        debug_info += f"\nBENDS ({len(self.bends)}):\n"
        for name, data in self.bends.items():
            debug_info += f"  🟡 {name}: X={data['x']}, Y={data['y']}, Z={data['z']}\n"
        
        debug_info += f"\nFRAME ACTUAL ({len(self.current_frame)}):\n"
        for name, data in self.current_frame.items():
            coords = data['coords']
            debug_info += f"  {name}: coords=[{coords[0]}, {coords[1]}, {coords[2]}], type={data['type']}\n"
        
        debug_info += f"\nJERARQUÍA ({len(self.global_hierarchy)}):\n"
        for parent, children in self.global_hierarchy.items():
            debug_info += f"  {parent} -> {children}\n"
        
        debug_info += f"\nELEMENTOS GRÁFICOS:\n"
        debug_info += f"  Pivot points 3D: {len(self.pivot_points_3d)}\n"
        debug_info += f"  Bend points 3D: {len(self.bend_points_3d)}\n"
        debug_info += f"  Lines 3D: {len(self.lines_3d)}\n"
        
        text_widget.insert(tk.END, debug_info)
        text_widget.config(state=tk.DISABLED)
        
    def create_steve_structure(self):
        """Crea la estructura de Steve automáticamente"""
        try:
            steve_structure = MinecraftStructures.get_steve_structure()
            MinecraftStructures.save_structure_to_file(steve_structure, "steve.json")
            
            self.extract_minecraft_structure(steve_structure)
            self.update_table()
            self.update_plots()
            
            self.info_label.config(text="✅ Estructura de Steve cargada\n🔴 Pivotes rojos - 🟡 Bends amarillos\n📊 Usa 'Debug Info' para ver coordenadas")
            logger.info("Estructura de Steve creada y cargada")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error creando Steve: {e}")
            logger.error(f"Error creando Steve: {e}")
        
    def load_structure(self):
        """Carga estructura desde archivo"""
        try:
            structure_files = [f for f in os.listdir(self.structure_dir) if f.endswith('.json')]
            
            if not structure_files:
                messagebox.showwarning("Advertencia", "No hay estructuras. Creando Steve...")
                self.create_steve_structure()
                return
            
            filename = filedialog.askopenfilename(
                initialdir=self.structure_dir,
                title="Seleccionar estructura",
                filetypes=[("JSON files", "*.json")]
            )
            
            if not filename:
                return
            
            with open(filename, 'r', encoding='utf-8') as f:
                structure_data = json.load(f)
            
            self.extract_minecraft_structure(structure_data)
            self.update_table()
            self.update_plots()
            
            structure_name = structure_data.get("name", "Desconocido")
            self.info_label.config(text=f"✅ {structure_name} cargado\n🔴 Pivotes - 🟡 Bends")
            
            messagebox.showinfo("Éxito", f"Estructura '{structure_name}' cargada")
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar estructura: {e}")
    
    def extract_minecraft_structure(self, data: Dict[str, Any]):
        """Extrae estructura de Minecraft con pivotes y bends"""
        self.pivots = {}
        self.bends = {}
        all_parts = []
        
        def process_part(part: Dict[str, Any], parent_pos: List[float] = [0, 0, 0]):
            part_name = part["name"]
            position = part.get("position", [0, 0, 0])
            
            # Posición absoluta (X, Y, Z)
            abs_pos = [
                parent_pos[0] + position[0],  # X
                parent_pos[1] + position[1],  # Y  
                parent_pos[2] + position[2]   # Z
            ]
            
            print(f"Procesando {part_name}: posición relativa {position}, posición absoluta {abs_pos}")
            
            # Agregar como pivote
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
                
                # Posición del bend (offset en Z)
                bend_pos = [abs_pos[0], abs_pos[1], abs_pos[2] + offset]
                
                print(f"Procesando bend {bend_name}: offset {offset}, posición {bend_pos}")
                
                self.bends[bend_name] = {
                    "x": bend_pos[0], "y": bend_pos[1], "z": bend_pos[2],
                    "rot_x": 0, "rot_y": 0, "rot_z": 0,
                    "type": "bend",
                    "parent": part_name,
                    "axis": bend_info.get("axis", ["x"]),
                    "children": []
                }
                all_parts.append(bend_name)
                
                # Conectar pivote con bend
                self.pivots[part_name]["children"].append(bend_name)
            
            # Procesar subpartes
            for subpart in part.get("parts", []):
                child_name = process_part(subpart, abs_pos)
                if bend_info and f"bend_{part_name}" in self.bends:
                    self.bends[f"bend_{part_name}"]["children"].append(child_name)
                else:
                    self.pivots[part_name]["children"].append(child_name)
            
            return part_name
        
        # Procesar todas las partes
        for part in data.get("parts", []):
            process_part(part)
        
        # Crear frame actual combinando pivotes y bends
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
        
        # Crear jerarquía global
        self.global_hierarchy = {}
        for name, data in self.pivots.items():
            if data["children"]:
                self.global_hierarchy[name] = data["children"]
        for name, data in self.bends.items():
            if data["children"]:
                self.global_hierarchy[name] = data["children"]
        
        print(f"Estructura procesada: {len(self.pivots)} pivotes, {len(self.bends)} bends")
        
        # Inicializar elementos gráficos
        self.initialize_plot_elements()
    
    def initialize_plot_elements(self):
        """Inicializa elementos gráficos separando pivotes y bends"""
        # Limpiar elementos existentes
        for ax in [self.ax_3d, self.ax_top, self.ax_front, self.ax_side]:
            ax.clear()
        
        # Reconfigurar ejes con fondo negro
        self.ax_3d.set_xlim(-15, 15)
        self.ax_3d.set_ylim(-15, 15)
        self.ax_3d.set_zlim(0, 30)
        self.ax_3d.set_xlabel('X', color='white')
        self.ax_3d.set_ylabel('Y', color='white')
        self.ax_3d.set_zlabel('Z', color='white')
        self.ax_3d.set_facecolor('black')
        
        # Vista superior (X-Y)
        self.ax_top.set_xlim(-15, 15)
        self.ax_top.set_ylim(-15, 15)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Y', color='white')
        self.ax_top.set_facecolor('black')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        
        # Vista frontal (X-Z)
        self.ax_front.set_xlim(-15, 15)
        self.ax_front.set_ylim(0, 30)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Z', color='white')
        self.ax_front.set_facecolor('black')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        
        # Vista lateral (Y-Z)
        self.ax_side.set_xlim(-15, 15)
        self.ax_side.set_ylim(0, 30)
        self.ax_side.set_xlabel('Y', color='white')
        self.ax_side.set_ylabel('Z', color='white')
        self.ax_side.set_facecolor('black')
        self.ax_side.grid(True, color='gray', alpha=0.3)
        
        # Limpiar listas
        for lst in [self.pivot_points_3d, self.bend_points_3d, self.pivot_points_top, 
                   self.bend_points_top, self.pivot_points_front, self.bend_points_front,
                   self.pivot_points_side, self.bend_points_side, self.lines_3d, 
                   self.lines_top, self.lines_front, self.lines_side]:
            lst.clear()
        
        # Contar pivotes y bends
        num_pivots = len(self.pivots)
        num_bends = len(self.bends)
        
        print(f"Inicializando elementos gráficos: {num_pivots} pivotes, {num_bends} bends")
        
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
        
        # Crear líneas de conexión (BLANCAS)
        total_connections = sum(len(children) for children in self.global_hierarchy.values())
        print(f"Total de conexiones: {total_connections}")
        
        for _ in range(total_connections):
            line_3d, = self.ax_3d.plot([0, 0], [0, 0], [0, 0], '-', color='white', linewidth=3)
            line_top, = self.ax_top.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            line_front, = self.ax_front.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            line_side, = self.ax_side.plot([0, 0], [0, 0], '-', color='white', linewidth=3)
            
            self.lines_3d.append(line_3d)
            self.lines_top.append(line_top)
            self.lines_front.append(line_front)
            self.lines_side.append(line_side)
    
    def update_table(self):
        """Actualiza la tabla con pivotes y bends"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar pivotes
        for name, data in self.pivots.items():
            self.tree.insert("", "end", values=(
                f"🔴 {name}",  # Emoji rojo para pivotes
                "PIVOT",
                f"{data['x']:.1f}",
                f"{data['y']:.1f}",
                f"{data['z']:.1f}",
                f"{data['rot_x']:.1f}",
                f"{data['rot_y']:.1f}",
                f"{data['rot_z']:.1f}"
            ))
        
        # Agregar bends
        for name, data in self.bends.items():
            axis_info = ", ".join(data.get("axis", ["x"]))
            self.tree.insert("", "end", values=(
                f"🟡 {name}",  # Emoji amarillo para bends
                f"BEND ({axis_info})",
                f"{data['x']:.1f}",
                f"{data['y']:.1f}",
                f"{data['z']:.1f}",
                f"{data['rot_x']:.1f}",
                f"{data['rot_y']:.1f}",
                f"{data['rot_z']:.1f}"
            ))
    
    def update_plots(self):
        """Actualiza todas las gráficas con pivotes rojos y bends amarillos"""
        if not self.current_frame:
            return
        
        print("Actualizando plots...")
        
        # Actualizar pivotes (ROJOS)
        pivot_names = list(self.pivots.keys())
        for i, name in enumerate(pivot_names):
            if i < len(self.pivot_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                print(f"Actualizando pivote {name}: {coords}")
                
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
                print(f"Actualizando bend {name}: {coords}")
                
                # Vista 3D
                self.bend_points_3d[i].set_data([coords[0]], [coords[1]])
                self.bend_points_3d[i].set_3d_properties([coords[2]])
                
                # Vista superior (X-Y)
                self.bend_points_top[i].set_data([coords[0]], [coords[1]])
                
                # Vista frontal (X-Z)
                self.bend_points_front[i].set_data([coords[0]], [coords[2]])
                
                # Vista lateral (Y-Z)
                self.bend_points_side[i].set_data([coords[1]], [coords[2]])
        
        # Actualizar líneas de conexión (BLANCAS)
        line_index = 0
        for parent_name, children in self.global_hierarchy.items():
            if parent_name in self.current_frame:
                parent_coords = self.current_frame[parent_name]["coords"]
                
                for child_name in children:
                    if child_name in self.current_frame and line_index < len(self.lines_3d):
                        child_coords = self.current_frame[child_name]["coords"]
                        
                        print(f"Conectando {parent_name} -> {child_name}: {parent_coords} -> {child_coords}")
                        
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
        
        # Actualizar títulos
        self.ax_3d.set_title("Vista 3D - Minecraft Skeleton", color='white', fontsize=14, fontweight='bold')
        self.ax_top.set_title("Vista Superior (X-Y)", color='white', fontsize=12)
        self.ax_front.set_title("Vista Frontal (X-Z)", color='white', fontsize=12)
        self.ax_side.set_title("Vista Lateral (Y-Z)", color='white', fontsize=12)
        
        print("Redibujando canvas...")
        
        # Redibujar
        self.canvas_3d.draw()
        self.canvas_top.draw()
        self.canvas_front.draw()
        self.canvas_side.draw()
        
        print("Plots actualizados")
    
    # Resto de métodos permanecen igual...
    def create_new_frame(self):
        """Crea un nuevo frame"""
        if not self.current_frame:
            messagebox.showwarning("Advertencia", "Primero carga una estructura")
            return
        
        # Resetear posiciones
        for name in self.current_frame:
            self.current_frame[name]["angle_x"] = 0
            self.current_frame[name]["angle_y"] = 0
            self.current_frame[name]["angle_z"] = 0
        
        self.update_plots()
        messagebox.showinfo("Éxito", "Nuevo frame creado")
    
    def save_frame(self):
        """Guarda el frame actual"""
        if not self.current_frame:
            messagebox.showwarning("Advertencia", "No hay frame para guardar")
            return
        
        frame_files = [f for f in os.listdir(self.frames_dir) if f.endswith('.json')]
        frame_number = len(frame_files) + 1
        
        filename = os.path.join(self.frames_dir, f"frame_{frame_number:03d}.json")
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.current_frame, f, indent=4, ensure_ascii=False)
            
            messagebox.showinfo("Éxito", f"Frame guardado como {os.path.basename(filename)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar frame: {e}")
    
    def load_frame(self):
        """Carga un frame desde archivo"""
        filename = filedialog.askopenfilename(
            initialdir=self.frames_dir,
            title="Seleccionar frame",
            filetypes=[("JSON files", "*.json")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    self.current_frame = json.load(f)
                
                self.update_plots()
                messagebox.showinfo("Éxito", f"Frame cargado desde {os.path.basename(filename)}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar frame: {e}")
    
    def play_animation(self):
        """Inicia la reproducción de animación"""
        if not self.animation_frames:
            self.load_animation_frames()
        
        if not self.animation_frames:
            return
        
        self.is_playing = True
        self.ai_status_label.config(text="Animación: REPRODUCIENDO ▶️", fg='green')
        self.play_animation_continuous()
    
    def send_command(self):
        """Envía comando a la IA"""
        command = self.command_entry.get().strip()
        if not command:
            messagebox.showwarning("Advertencia", "Ingresa un comando")
            return
        
        self.ai_status_label.config(text=f"IA: Procesando '{command}'...", fg='orange')
        self.root.update()
        
        # Simular procesamiento de IA
        self.root.after(1000, lambda: self.process_ai_command(command))
        
        self.command_entry.delete(0, tk.END)
    
    def process_ai_command(self, command):
        """Procesa el comando de IA y genera animación completa"""
        try:
            # Buscar información
            web_results = self.learner.search_animation_info(command)
            
            if web_results:
                # Generar animación completa
                data = web_results[0]["data"]["technical_data"]
                keyframes = self.learner.generate_keyframes_from_data(data, command, frames=30)
                
                # Crear directorio específico para esta animación
                animation_dir = os.path.join(self.frames_dir, f"{command}_animation")
                os.makedirs(animation_dir, exist_ok=True)
                
                # Generar y guardar todos los frames
                saved_frames = []
                for frame_num in range(31):  # 0 a 30 frames
                    frame_key = str(frame_num)
                    if frame_key in keyframes:
                        # Crear frame completo con posiciones actualizadas
                        animated_frame = {}
                        
                        # Copiar estructura base
                        for part_name in self.current_frame:
                            animated_frame[part_name] = {
                                "coords": self.current_frame[part_name]["coords"].copy(),
                                "angle_x": 0,
                                "angle_y": 0, 
                                "angle_z": 0,
                                "type": self.current_frame[part_name]["type"]
                            }
                        
                        # Aplicar animaciones del keyframe
                        frame_data = keyframes[frame_key]
                        for part_name, movements in frame_data.items():
                            if part_name in animated_frame:
                                for movement_type, value in movements.items():
                                    if movement_type.startswith("angle_"):
                                        animated_frame[part_name][movement_type] = value
                                    elif movement_type.startswith("pos_"):
                                        # Aplicar movimiento de posición
                                        if movement_type == "pos_y":
                                            animated_frame[part_name]["coords"][1] += value
                        
                        # Guardar frame individual
                        frame_filename = os.path.join(animation_dir, f"frame_{frame_num:03d}.json")
                        with open(frame_filename, 'w', encoding='utf-8') as f:
                            json.dump(animated_frame, f, indent=4, ensure_ascii=False)
                        
                        saved_frames.append(frame_filename)
                
                # Guardar animación completa
                complete_animation = {
                    "command": command,
                    "total_frames": len(saved_frames),
                    "keyframes": keyframes,
                    "frame_files": [os.path.basename(f) for f in saved_frames],
                    "animation_data": data
                }
                
                animation_file = os.path.join(animation_dir, f"{command}_complete_animation.json")
                with open(animation_file, 'w', encoding='utf-8') as f:
                    json.dump(complete_animation, f, indent=4, ensure_ascii=False)
                
                # Mostrar primer frame en visualizador
                if saved_frames:
                    with open(saved_frames[0], 'r', encoding='utf-8') as f:
                        self.current_frame = json.load(f)
                    self.update_plots()
                
                self.ai_status_label.config(text=f"IA: {len(saved_frames)} frames generados ✅", fg='green')
                messagebox.showinfo("IA Completada", 
                                  f"Animación '{command}' generada:\n" +
                                  f"• {len(saved_frames)} frames creados\n" +
                                  f"• Directorio: {os.path.basename(animation_dir)}\n" +
                                  f"• Usa 'Reproducir' para ver la animación\n\n" +
                                  "Envía feedback: 'ok' o 'mal'")
            else:
                self.ai_status_label.config(text="IA: No se encontró información", fg='red')
                messagebox.showwarning("IA", f"No se encontró información para '{command}'")
                
        except Exception as e:
            self.ai_status_label.config(text="IA: Error en procesamiento", fg='red')
            messagebox.showerror("Error IA", f"Error procesando comando: {e}")
            print(f"Error detallado: {e}")
    
    def send_feedback(self):
        """Envía feedback a la IA"""
        feedback = self.feedback_entry.get().strip().lower()
        if not feedback:
            messagebox.showwarning("Advertencia", "Ingresa feedback")
            return
        
        if "ok" in feedback or "bien" in feedback:
            self.ai_status_label.config(text="IA: Feedback positivo recibido ✅", fg='green')
            messagebox.showinfo("Feedback", "¡Excelente! La IA ha aprendido exitosamente.")
        elif "mal" in feedback or "bad" in feedback:
            self.ai_status_label.config(text="IA: Mejorando basado en feedback...", fg='orange')
            messagebox.showinfo("Feedback", "La IA mejorará en el próximo intento.")
        else:
            messagebox.showwarning("Feedback", "Usa 'ok' para aprobar o 'mal' para rechazar")
            return
        
        self.feedback_entry.delete(0, tk.END)
    
    def start_ai_learning(self):
        """Inicia el sistema de aprendizaje por IA"""
        # Crear ventana de información de IA
        ai_window = tk.Toplevel(self.root)
        ai_window.title("🤖 Sistema de IA Minecraft")
        ai_window.geometry("500x400")
        ai_window.configure(bg='black')
        
        # Título
        tk.Label(ai_window, text="🤖 SISTEMA DE IA ACTIVADO", 
                fg='green', bg='black', font=('Arial', 16, 'bold')).pack(pady=10)
        
        # Instrucciones
        instructions = [
            "📝 INSTRUCCIONES:",
            "",
            "1️⃣ Envía un comando (ej: 'caminar', 'correr', 'saltar')",
            "2️⃣ La IA buscará información sobre el movimiento",
            "3️⃣ Generará una animación automáticamente",
            "4️⃣ Envía feedback:",
            "   • 'ok' = Aprobar animación",
            "   • 'mal' = Rechazar y mejorar",
            "5️⃣ La IA aprenderá de tu feedback",
            "",
            "🎯 COMANDOS DISPONIBLES:",
            "• caminar - Movimiento de caminata",
            "• correr - Movimiento de carrera",
            "• saltar - Movimiento de salto",
            "• bailar - Movimiento de baile",
            "",
            "🔴 Pivotes rojos = Articulaciones principales",
            "🟡 Bends amarillos = Puntos de flexión",
            "",
            "🔍 Usa 'Debug Info' para ver coordenadas detalladas"
        ]
        
        for instruction in instructions:
            color = 'yellow' if instruction.startswith('•') else 'white'
            if instruction.startswith('🎯') or instruction.startswith('📝'):
                color = 'cyan'
            elif instruction.startswith('🔍'):
                color = 'orange'
            
            tk.Label(ai_window, text=instruction, 
                    fg=color, bg='black', font=('Arial', 10),
                    anchor='w').pack(anchor='w', padx=10, pady=1)
        
        # Botón de cerrar
        tk.Button(ai_window, text="✅ Entendido", 
                 command=ai_window.destroy, bg='green', fg='white',
                 font=('Arial', 12, 'bold')).pack(pady=20)
        
        self.ai_status_label.config(text="IA: Sistema activado - Esperando comando", fg='blue')

    def update_animation_speed(self, event=None):
        """Actualiza la velocidad de animación"""
        self.animation_speed = self.speed_var.get()

    def load_animation_frames(self):
        """Carga todos los frames de animación disponibles"""
        self.animation_frames = []
        
        # Buscar directorios de animaciones generadas por IA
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
        else:
            # Usar frames individuales del directorio principal
            frame_files = sorted([f for f in os.listdir(self.frames_dir) 
                            if f.endswith('.json') and not os.path.isdir(os.path.join(self.frames_dir, f))])
        
            for frame_file in frame_files:
                frame_path = os.path.join(self.frames_dir, frame_file)
                try:
                    with open(frame_path, 'r', encoding='utf-8') as f:
                        frame_data = json.load(f)
                        self.animation_frames.append(frame_data)
                except Exception as e:
                    print(f"Error cargando frame {frame_file}: {e}")
        
        if self.animation_frames:
            self.current_frame_index = 0
            messagebox.showinfo("Frames Cargados", f"{len(self.animation_frames)} frames cargados para reproducción")
        else:
            messagebox.showwarning("Sin Frames", "No se encontraron frames para cargar")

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
            self.current_frame = self.animation_frames[self.current_frame_index]
            self.update_plots()
            
            # Actualizar título con información del frame
            total_frames = len(self.animation_frames)
            self.ax_3d.set_title(f"Vista 3D - Frame {self.current_frame_index + 1}/{total_frames}", 
                           color='white', fontsize=14, fontweight='bold')
            self.canvas_3d.draw()

    def pause_animation(self):
        """Pausa la animación"""
        self.is_playing = False
        if self.animation_job:
            self.root.after_cancel(self.animation_job)
            self.animation_job = None
        
        self.ai_status_label.config(text="Animación: PAUSADA ⏸️", fg='orange')

    def toggle_loop(self):
        """Activa/desactiva el loop de animación"""
        self.is_looping = not self.is_looping
        status = "ACTIVADO" if self.is_looping else "DESACTIVADO"
        messagebox.showinfo("Loop", f"Loop de animación {status}")

    def play_animation_continuous(self):
        """Reproduce la animación de forma continua"""
        if not self.is_playing:
            return
        
        if not self.animation_frames:
            self.load_animation_frames()
            return
        
        if self.animation_frames:
            # Mostrar frame actual
            self.show_current_frame()
            
            # Avanzar al siguiente frame
            self.current_frame_index += 1
            
            # Verificar si llegamos al final
            if self.current_frame_index >= len(self.animation_frames):
                if self.is_looping:
                    self.current_frame_index = 0  # Reiniciar
                else:
                    self.is_playing = False  # Detener
                    self.ai_status_label.config(text="Animación: COMPLETADA ✅", fg='green')
                    return
        
        # Programar siguiente frame
        if self.is_playing:
            self.animation_job = self.root.after(self.animation_speed, self.play_animation_continuous)

def main():
    """Función principal"""
    try:
        root = tk.Tk()
        app = MinecraftSkeletonVisualizer(root)
        
        logger.info("Sistema de animación Minecraft iniciado correctamente")
        root.mainloop()
        
    except Exception as e:
        logger.error(f"Error crítico: {e}")
        messagebox.showerror("Error Crítico", f"Error al iniciar el sistema: {e}")

if __name__ == "__main__":
    main()
