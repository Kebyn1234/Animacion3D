import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import json
import os
import math
from typing import Dict, List, Tuple, Any

class MinecraftSkeletonVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title("Minecraft Skeleton AI Animator")
        self.root.geometry("1600x1000")
        
        # Directorios
        self.structure_dir = "estructura"
        self.frames_dir = "frames_output"
        
        # Variables
        self.current_frame = {}
        self.global_hierarchy = {}
        self.pivots = {}
        self.bends = {}
        self.show_3d = True
        
        # Colores específicos: Pivotes ROJOS, Bends AMARILLOS
        self.pivot_colors = {
            "pivot": "red",      # Puntos rojos para pivotes
            "bend": "yellow"     # Puntos amarillos para bends
        }
        
        # Crear directorios
        os.makedirs(self.structure_dir, exist_ok=True)
        os.makedirs(self.frames_dir, exist_ok=True)
        
        self.setup_plots()
        self.setup_ui()
        
    def setup_plots(self):
        """Configura las gráficas con fondo negro como en la imagen"""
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
        
        # Vista frontal
        self.fig_front = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_front = self.fig_front.add_subplot(111, facecolor='black')
        self.ax_front.set_xlim(-15, 15)
        self.ax_front.set_ylim(0, 30)
        self.ax_front.set_xlabel('Y', color='white')
        self.ax_front.set_ylabel('Z', color='white')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        
        # Vista lateral
        self.fig_side = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_side = self.fig_side.add_subplot(111, facecolor='black')
        self.ax_side.set_xlim(-15, 15)
        self.ax_side.set_ylim(0, 30)
        self.ax_side.set_xlabel('X', color='white')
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
        controls_frame = tk.Frame(self.root, bg='darkgray')
        controls_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # Botones principales
        tk.Button(controls_frame, text="Cargar Estructura", 
                 command=self.load_structure, bg='lightblue').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Crear Steve", 
                 command=self.create_steve_structure, bg='lightgreen').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Nuevo Frame", 
                 command=self.create_new_frame, bg='lightyellow').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Guardar Frame", 
                 command=self.save_frame, bg='lightcoral').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Cargar Frame", 
                 command=self.load_frame, bg='lightpink').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Reproducir Animación", 
                 command=self.play_animation, bg='orange').pack(side=tk.LEFT, padx=5)
        tk.Button(controls_frame, text="Iniciar IA", 
                 command=self.start_ai_learning, bg='purple', fg='white').pack(side=tk.LEFT, padx=5)
        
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
        info_frame = tk.LabelFrame(parent, text="Información de Estructura", bg='lightgray')
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.info_label = tk.Label(info_frame, text="No hay estructura cargada", 
                                  bg='lightgray', wraplength=350)
        self.info_label.pack(padx=5, pady=5)
        
        # Tabla de partes
        table_frame = tk.LabelFrame(parent, text="Estructura del Esqueleto", bg='lightgray')
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("Parte", "Tipo", "X", "Y", "Z", "Rot_X", "Rot_Y", "Rot_Z")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=60)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Panel de comandos IA
        ai_frame = tk.LabelFrame(parent, text="Control de IA", bg='lightgray')
        ai_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(ai_frame, text="Comando:", bg='lightgray').pack(anchor=tk.W)
        self.command_entry = tk.Entry(ai_frame, width=30)
        self.command_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="Enviar Comando", 
                 command=self.send_command, bg='green', fg='white').pack(pady=2)
        
        tk.Label(ai_frame, text="Feedback:", bg='lightgray').pack(anchor=tk.W)
        self.feedback_entry = tk.Entry(ai_frame, width=30)
        self.feedback_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="Enviar Feedback", 
                 command=self.send_feedback, bg='blue', fg='white').pack(pady=2)
        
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
        
    def create_steve_structure(self):
        """Crea la estructura de Steve automáticamente"""
        from minecraft_structures import MinecraftStructures
        
        steve_structure = MinecraftStructures.get_steve_structure()
        MinecraftStructures.save_structure_to_file(steve_structure, "steve.json")
        
        self.extract_minecraft_structure(steve_structure)
        self.update_table()
        self.update_plots()
        
        messagebox.showinfo("Éxito", "Estructura de Steve creada y cargada")
        
    def load_structure(self):
        """Carga estructura desde archivo"""
        try:
            structure_files = [f for f in os.listdir(self.structure_dir) if f.endswith('.json')]
            
            if not structure_files:
                messagebox.showwarning("Advertencia", "No hay estructuras disponibles. Creando Steve...")
                self.create_steve_structure()
                return
            
            # Si hay múltiples archivos, permitir selección
            if len(structure_files) > 1:
                filename = filedialog.askopenfilename(
                    initialdir=self.structure_dir,
                    title="Seleccionar estructura",
                    filetypes=[("JSON files", "*.json")]
                )
                if not filename:
                    return
            else:
                filename = os.path.join(self.structure_dir, structure_files[0])
            
            with open(filename, 'r', encoding='utf-8') as f:
                structure_data = json.load(f)
            
            self.extract_minecraft_structure(structure_data)
            self.update_table()
            self.update_plots()
            
            structure_name = structure_data.get("name", "Desconocido")
            self.info_label.config(text=f"Estructura cargada: {structure_name}")
            
            messagebox.showinfo("Éxito", f"Estructura '{structure_name}' cargada correctamente")
            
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
            part_type = part.get("type", "pivot")
            
            # Posición absoluta
            abs_pos = [
                parent_pos[0] + position[0],
                parent_pos[1] + position[1],
                parent_pos[2] + position[2]
            ]
            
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
                
                # Posición del bend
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
        
        for ax, xlabel, ylabel in [(self.ax_top, 'X', 'Y'), (self.ax_front, 'Y', 'Z'), (self.ax_side, 'X', 'Z')]:
            if ax == self.ax_top:
                ax.set_xlim(-15, 15)
                ax.set_ylim(-15, 15)
            else:
                ax.set_xlim(-15, 15)
                ax.set_ylim(0, 30)
            ax.set_xlabel(xlabel, color='white')
            ax.set_ylabel(ylabel, color='white')
            ax.set_facecolor('black')
            ax.grid(True, color='gray', alpha=0.3)
        
        # Limpiar listas
        for lst in [self.pivot_points_3d, self.bend_points_3d, self.pivot_points_top, 
                   self.bend_points_top, self.pivot_points_front, self.bend_points_front,
                   self.pivot_points_side, self.bend_points_side, self.lines_3d, 
                   self.lines_top, self.lines_front, self.lines_side]:
            lst.clear()
        
        # Contar pivotes y bends
        num_pivots = len(self.pivots)
        num_bends = len(self.bends)
        
        # Crear puntos para pivotes (ROJOS)
        for _ in range(num_pivots):
            pivot_3d, = self.ax_3d.plot([0], [0], [0], 'o', color='red', markersize=10, label='Pivotes')
            pivot_top, = self.ax_top.plot([0], [0], 'o', color='red', markersize=10)
            pivot_front, = self.ax_front.plot([0], [0], 'o', color='red', markersize=10)
            pivot_side, = self.ax_side.plot([0], [0], 'o', color='red', markersize=10)
            
            self.pivot_points_3d.append(pivot_3d)
            self.pivot_points_top.append(pivot_top)
            self.pivot_points_front.append(pivot_front)
            self.pivot_points_side.append(pivot_side)
        
        # Crear puntos para bends (AMARILLOS)
        for _ in range(num_bends):
            bend_3d, = self.ax_3d.plot([0], [0], [0], 'o', color='yellow', markersize=8, label='Bends')
            bend_top, = self.ax_top.plot([0], [0], 'o', color='yellow', markersize=8)
            bend_front, = self.ax_front.plot([0], [0], 'o', color='yellow', markersize=8)
            bend_side, = self.ax_side.plot([0], [0], 'o', color='yellow', markersize=8)
            
            self.bend_points_3d.append(bend_3d)
            self.bend_points_top.append(bend_top)
            self.bend_points_front.append(bend_front)
            self.bend_points_side.append(bend_side)
        
        # Crear líneas de conexión (BLANCAS)
        total_connections = sum(len(children) for children in self.global_hierarchy.values())
        for _ in range(total_connections):
            line_3d, = self.ax_3d.plot([0, 0], [0, 0], [0, 0], '-', color='white', linewidth=2)
            line_top, = self.ax_top.plot([0, 0], [0, 0], '-', color='white', linewidth=2)
            line_front, = self.ax_front.plot([0, 0], [0, 0], '-', color='white', linewidth=2)
            line_side, = self.ax_side.plot([0, 0], [0, 0], '-', color='white', linewidth=2)
            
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
        
        # Actualizar pivotes (ROJOS)
        pivot_names = list(self.pivots.keys())
        for i, name in enumerate(pivot_names):
            if i < len(self.pivot_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                
                # Vista 3D
                self.pivot_points_3d[i].set_data([coords[0]], [coords[1]])
                self.pivot_points_3d[i].set_3d_properties([coords[2]])
                
                # Vistas 2D
                self.pivot_points_top[i].set_data([coords[0]], [coords[1]])
                self.pivot_points_front[i].set_data([coords[1]], [coords[2]])
                self.pivot_points_side[i].set_data([coords[0]], [coords[2]])
        
        # Actualizar bends (AMARILLOS)
        bend_names = list(self.bends.keys())
        for i, name in enumerate(bend_names):
            if i < len(self.bend_points_3d) and name in self.current_frame:
                coords = self.current_frame[name]["coords"]
                
                # Vista 3D
                self.bend_points_3d[i].set_data([coords[0]], [coords[1]])
                self.bend_points_3d[i].set_3d_properties([coords[2]])
                
                # Vistas 2D
                self.bend_points_top[i].set_data([coords[0]], [coords[1]])
                self.bend_points_front[i].set_data([coords[1]], [coords[2]])
                self.bend_points_side[i].set_data([coords[0]], [coords[2]])
        
        # Actualizar líneas de conexión (BLANCAS)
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
                        
                        # Vistas 2D
                        self.lines_top[line_index].set_data(
                            [parent_coords[0], child_coords[0]],
                            [parent_coords[1], child_coords[1]]
                        )
                        self.lines_front[line_index].set_data(
                            [parent_coords[1], child_coords[1]],
                            [parent_coords[2], child_coords[2]]
                        )
                        self.lines_side[line_index].set_data(
                            [parent_coords[0], child_coords[0]],
                            [parent_coords[2], child_coords[2]]
                        )
                        
                        line_index += 1
        
        # Actualizar títulos
        self.ax_3d.set_title("Vista 3D - Minecraft Skeleton", color='white', fontsize=12)
        self.ax_top.set_title("Vista Superior (X-Y)", color='white', fontsize=12)
        self.ax_front.set_title("Vista Frontal (Y-Z)", color='white', fontsize=12)
        self.ax_side.set_title("Vista Lateral (X-Z)", color='white', fontsize=12)
        
        # Redibujar
        self.canvas_3d.draw()
        self.canvas_top.draw()
        self.canvas_front.draw()
        self.canvas_side.draw()
    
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
        """Reproduce una animación"""
        frame_files = sorted([f for f in os.listdir(self.frames_dir) if f.endswith('.json')])
        
        if not frame_files:
            messagebox.showwarning("Advertencia", "No hay frames para reproducir")
            return
        
        for frame_file in frame_files:
            try:
                with open(os.path.join(self.frames_dir, frame_file), 'r', encoding='utf-8') as f:
                    self.current_frame = json.load(f)
                
                self.update_plots()
                self.root.update()
                self.root.after(150)  # Pausa entre frames
                
            except Exception as e:
                print(f"Error al reproducir frame {frame_file}: {e}")
    
    def send_command(self):
        """Envía comando a la IA"""
        command = self.command_entry.get().strip()
        if not command:
            messagebox.showwarning("Advertencia", "Ingresa un comando")
            return
        
        try:
            with open("command.txt", 'w', encoding='utf-8') as f:
                f.write(command)
            
            self.command_entry.delete(0, tk.END)
            messagebox.showinfo("Éxito", f"Comando '{command}' enviado a la IA")
        except Exception as e:
            messagebox.showerror("Error", f"Error al enviar comando: {e}")
    
    def send_feedback(self):
        """Envía feedback a la IA"""
        feedback = self.feedback_entry.get().strip()
        if not feedback:
            messagebox.showwarning("Advertencia", "Ingresa feedback")
            return
        
        try:
            with open("feedback.txt", 'w', encoding='utf-8') as f:
                f.write(feedback)
            
            self.feedback_entry.delete(0, tk.END)
            messagebox.showinfo("Éxito", f"Feedback '{feedback}' enviado a la IA")
        
            messagebox.showinfo("Éxito", f"Feedback '{feedback}' enviado a la IA")
        except Exception as e:
            messagebox.showerror("Error", f"Error al enviar feedback: {e}")
    
    def start_ai_learning(self):
        """Inicia el sistema de aprendizaje por IA"""
        try:
            from web_learning_system import ReinforcementLearningAnimator
            
            # Crear ventana de progreso
            progress_window = tk.Toplevel(self.root)
            progress_window.title("IA Aprendiendo...")
            progress_window.geometry("400x200")
            progress_window.configure(bg='black')
            
            tk.Label(progress_window, text="🤖 Sistema de IA Iniciado", 
                    fg='green', bg='black', font=('Arial', 14, 'bold')).pack(pady=10)
            
            status_label = tk.Label(progress_window, text="Esperando comando...", 
                                  fg='white', bg='black', font=('Arial', 10))
            status_label.pack(pady=5)
            
            tk.Label(progress_window, text="Envía un comando como 'caminar', 'correr', 'saltar'", 
                    fg='yellow', bg='black', font=('Arial', 9)).pack(pady=5)
            
            tk.Label(progress_window, text="Luego envía feedback: 'ok' para aprobar o 'mal' para rechazar", 
                    fg='orange', bg='black', font=('Arial', 9)).pack(pady=5)
            
            # Iniciar IA en hilo separado (simulado)
            messagebox.showinfo("IA Iniciada", 
                              "Sistema de aprendizaje por refuerzo iniciado.\n\n" +
                              "1. Envía un comando (ej: 'caminar')\n" +
                              "2. La IA buscará información y creará animación\n" +
                              "3. Envía feedback: 'ok' o 'mal'\n" +
                              "4. La IA aprenderá y mejorará")
            
        except ImportError:
            messagebox.showerror("Error", "No se pudo importar el sistema de IA")
        except Exception as e:
            messagebox.showerror("Error", f"Error al iniciar IA: {e}")

def main():
    """Función principal"""
    root = tk.Tk()
    app = MinecraftSkeletonVisualizer(root)
    
    # Cargar Steve automáticamente
    root.after(500, app.create_steve_structure)
    
    root.mainloop()

if __name__ == "__main__":
    main()
