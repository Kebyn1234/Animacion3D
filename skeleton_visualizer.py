#!/usr/bin/env python3
"""
Visualizador de esqueletos con capacidad de trazado manual
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import json
import os
from typing import Dict, List, Tuple, Any, Optional
from .data_structures import SkeletonStructure, SkeletonPoint, SkeletonConnection

class ManualTracingTool:
    """Herramienta para trazado manual de conexiones"""
    
    def __init__(self, visualizer):
        self.visualizer = visualizer
        self.tracing_mode = False
        self.selected_points = []
        self.temp_lines = []
        
    def toggle_tracing_mode(self):
        """Activa/desactiva el modo de trazado manual"""
        self.tracing_mode = not self.tracing_mode
        if self.tracing_mode:
            self.visualizer.info_label.config(text="🖊️ MODO TRAZADO ACTIVADO\nHaz clic en dos puntos para conectarlos")
            self.setup_click_handlers()
        else:
            self.visualizer.info_label.config(text="Modo trazado desactivado")
            self.clear_selection()
            self.remove_click_handlers()
    
    def setup_click_handlers(self):
        """Configura los manejadores de clic para el trazado"""
        # Conectar eventos de clic en los canvas
        self.visualizer.canvas_3d.mpl_connect('button_press_event', self.on_canvas_click)
        self.visualizer.canvas_front.mpl_connect('button_press_event', self.on_canvas_click)
        self.visualizer.canvas_top.mpl_connect('button_press_event', self.on_canvas_click)
        self.visualizer.canvas_side.mpl_connect('button_press_event', self.on_canvas_click)
    
    def remove_click_handlers(self):
        """Remueve los manejadores de clic"""
        # Los eventos se desconectan automáticamente al cambiar de modo
        pass
    
    def on_canvas_click(self, event):
        """Maneja los clics en el canvas para seleccionar puntos"""
        if not self.tracing_mode or event.inaxes is None:
            return
        
        # Encontrar el punto más cercano al clic
        closest_point = self.find_closest_point(event.xdata, event.ydata, event.inaxes)
        
        if closest_point:
            self.select_point(closest_point)
    
    def find_closest_point(self, x, y, axes) -> Optional[str]:
        """Encuentra el punto más cercano a las coordenadas del clic"""
        min_distance = float('inf')
        closest_point = None
        
        for name, point in self.visualizer.skeleton.points.items():
            # Convertir coordenadas 3D a coordenadas del axes específico
            if axes == self.visualizer.ax_front:  # Vista frontal (X-Y)
                px, py = point.x, point.y
            elif axes == self.visualizer.ax_top:  # Vista superior (X-Z)
                px, py = point.x, point.z
            elif axes == self.visualizer.ax_side:  # Vista lateral (Z-Y)
                px, py = point.z, point.y
            else:  # Vista 3D - más complejo
                continue
            
            distance = np.sqrt((px - x)**2 + (py - y)**2)
            if distance < min_distance and distance < 2:  # Tolerancia de 2 unidades
                min_distance = distance
                closest_point = name
        
        return closest_point
    
    def select_point(self, point_name: str):
        """Selecciona un punto para trazado"""
        if point_name in self.selected_points:
            return
        
        self.selected_points.append(point_name)
        
        # Resaltar punto seleccionado
        self.highlight_selected_points()
        
        if len(self.selected_points) == 2:
            # Crear conexión entre los dos puntos seleccionados
            self.create_manual_connection()
            self.clear_selection()
    
    def highlight_selected_points(self):
        """Resalta los puntos seleccionados"""
        # Actualizar visualización para mostrar puntos seleccionados
        self.visualizer.update_plots()
        
        # Agregar indicadores visuales para puntos seleccionados
        for point_name in self.selected_points:
            if point_name in self.visualizer.skeleton.points:
                point = self.visualizer.skeleton.points[point_name]
                
                # Agregar círculo de selección en todas las vistas
                circle_3d = plt.Circle((point.x, point.y), 1.5, fill=False, color='cyan', linewidth=3)
                circle_front = plt.Circle((point.x, point.y), 1.5, fill=False, color='cyan', linewidth=3)
                circle_top = plt.Circle((point.x, point.z), 1.5, fill=False, color='cyan', linewidth=3)
                circle_side = plt.Circle((point.z, point.y), 1.5, fill=False, color='cyan', linewidth=3)
                
                self.visualizer.ax_front.add_patch(circle_front)
                self.visualizer.ax_top.add_patch(circle_top)
                self.visualizer.ax_side.add_patch(circle_side)
                
                self.temp_lines.extend([circle_front, circle_top, circle_side])
        
        # Redibujar
        self.visualizer.canvas_front.draw()
        self.visualizer.canvas_top.draw()
        self.visualizer.canvas_side.draw()
    
    def create_manual_connection(self):
        """Crea una conexión manual entre dos puntos seleccionados"""
        if len(self.selected_points) != 2:
            return
        
        point1, point2 = self.selected_points
        
        # Agregar conexión manual al esqueleto
        self.visualizer.skeleton.add_connection(point1, point2, "manual")
        
        # Actualizar visualización
        self.visualizer.update_plots()
        
        messagebox.showinfo("Conexión Creada", f"Conexión manual creada entre {point1} y {point2}")
    
    def clear_selection(self):
        """Limpia la selección actual"""
        self.selected_points.clear()
        
        # Limpiar elementos temporales
        for element in self.temp_lines:
            try:
                element.remove()
            except:
                pass
        self.temp_lines.clear()
        
        # Redibujar
        self.visualizer.canvas_front.draw()
        self.visualizer.canvas_top.draw()
        self.visualizer.canvas_side.draw()

class SkeletonVisualizer:
    """Visualizador principal con capacidad de trazado manual"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("🎮 Minecraft Skeleton AI - Con Trazado Manual")
        self.root.geometry("1600x1000")
        self.root.configure(bg='darkgray')
        
        # Inicializar estructura de esqueleto
        self.skeleton = SkeletonStructure()
        self.current_frame = {}
        
        # Herramienta de trazado manual
        self.tracing_tool = ManualTracingTool(self)
        
        # Variables de animación
        self.animation_frames = []
        self.current_frame_index = 0
        self.is_playing = False
        self.animation_speed = 150
        
        # Directorios
        self.structure_dir = "estructura"
        self.frames_dir = "frames_output"
        os.makedirs(self.structure_dir, exist_ok=True)
        os.makedirs(self.frames_dir, exist_ok=True)
        
        self.setup_plots()
        self.setup_ui()
        
        # Crear estructura inicial
        self.root.after(500, self.create_steve_structure)
    
    def setup_plots(self):
        """Configura las gráficas"""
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
        
        # Vista frontal (X-Y)
        self.fig_front = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_front = self.fig_front.add_subplot(111, facecolor='black')
        self.ax_front.set_xlim(-15, 15)
        self.ax_front.set_ylim(0, 30)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Y', color='white')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        
        # Vista superior (X-Z)
        self.fig_top = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_top = self.fig_top.add_subplot(111, facecolor='black')
        self.ax_top.set_xlim(-15, 15)
        self.ax_top.set_ylim(-15, 15)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Z', color='white')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        
        # Vista lateral (Z-Y)
        self.fig_side = plt.Figure(figsize=(6, 6), facecolor='black')
        self.ax_side = self.fig_side.add_subplot(111, facecolor='black')
        self.ax_side.set_xlim(-15, 15)
        self.ax_side.set_ylim(0, 30)
        self.ax_side.set_xlabel('Z', color='white')
        self.ax_side.set_ylabel('Y', color='white')
        self.ax_side.grid(True, color='gray', alpha=0.3)
    
    def setup_ui(self):
        """Configura la interfaz de usuario"""
        # Frame de controles superior
        controls_frame = tk.Frame(self.root, bg='darkgray', height=80)
        controls_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        controls_frame.pack_propagate(False)
        
        # Título
        title_label = tk.Label(controls_frame, text="🤖 MINECRAFT AI ANIMATOR - CON TRAZADO MANUAL", 
                              font=('Arial', 14, 'bold'), fg='white', bg='darkgray')
        title_label.pack(side=tk.TOP, pady=2)
        
        # Botones principales
        button_frame1 = tk.Frame(controls_frame, bg='darkgray')
        button_frame1.pack(side=tk.TOP, fill=tk.X, pady=2)
        
        buttons1 = [
            ("🏗️ Crear Steve", self.create_steve_structure, 'lightgreen'),
            ("📁 Cargar", self.load_structure, 'lightblue'),
            ("🎬 Nuevo Frame", self.create_new_frame, 'lightyellow'),
            ("💾 Guardar", self.save_frame, 'lightcoral'),
            ("▶️ Reproducir", self.play_animation, 'orange'),
            ("🤖 IA", self.start_ai_learning, 'purple'),
            ("🔍 Debug", self.show_debug_info, 'cyan')
        ]
        
        for text, command, color in buttons1:
            btn = tk.Button(button_frame1, text=text, command=command, 
                           bg=color, fg='black' if color != 'purple' else 'white',
                           font=('Arial', 8, 'bold'), padx=5)
            btn.pack(side=tk.LEFT, padx=2)
        
        # Botones de trazado manual
        button_frame2 = tk.Frame(controls_frame, bg='darkgray')
        button_frame2.pack(side=tk.TOP, fill=tk.X, pady=2)
        
        # Botón principal de trazado
        self.trace_button = tk.Button(button_frame2, text="🖊️ REALIZAR TRAZOS", 
                                     command=self.toggle_manual_tracing, 
                                     bg='lime', fg='black', font=('Arial', 10, 'bold'))
        self.trace_button.pack(side=tk.LEFT, padx=5)
        
        # Botones de control de trazado
        trace_buttons = [
            ("🗑️ Limpiar Trazos", self.clear_manual_traces, 'red'),
            ("↩️ Deshacer", self.undo_last_trace, 'yellow'),
            ("💾 Guardar Trazos", self.save_manual_traces, 'lightgreen'),
            ("📂 Cargar Trazos", self.load_manual_traces, 'lightblue')
        ]
        
        for text, command, color in trace_buttons:
            btn = tk.Button(button_frame2, text=text, command=command, 
                           bg=color, fg='black', font=('Arial', 8, 'bold'), padx=3)
            btn.pack(side=tk.LEFT, padx=2)
        
        # Frame principal
        main_frame = tk.Frame(self.root)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Panel izquierdo
        left_panel = tk.Frame(main_frame, width=400, bg='lightgray')
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        left_panel.pack_propagate(False)
        
        self.setup_control_panel(left_panel)
        
        # Panel derecho
        right_panel = tk.Frame(main_frame)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.setup_plot_panels(right_panel)
    
    def setup_control_panel(self, parent):
        """Configura el panel de controles"""
        # Información
        info_frame = tk.LabelFrame(parent, text="📊 Información", 
                                  bg='lightgray', font=('Arial', 10, 'bold'))
        info_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.info_label = tk.Label(info_frame, text="Sistema listo. Usa 'Realizar Trazos' para conexiones manuales.", 
                                  bg='lightgray', wraplength=350, font=('Arial', 9))
        self.info_label.pack(padx=5, pady=5)
        
        # Panel de trazado manual
        trace_frame = tk.LabelFrame(parent, text="🖊️ Control de Trazado Manual", 
                                   bg='lightgray', font=('Arial', 10, 'bold'))
        trace_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(trace_frame, text="1. Activa 'Realizar Trazos'", 
                bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        tk.Label(trace_frame, text="2. Haz clic en dos puntos para conectarlos", 
                bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        tk.Label(trace_frame, text="3. Los puntos se conectarán automáticamente", 
                bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        
        # Estado del trazado
        self.trace_status_label = tk.Label(trace_frame, text="Trazado: INACTIVO", 
                                          bg='lightgray', fg='red', font=('Arial', 9, 'bold'))
        self.trace_status_label.pack(pady=5)
        
        # Contador de conexiones manuales
        self.manual_connections_label = tk.Label(trace_frame, text="Conexiones manuales: 0", 
                                                bg='lightgray', font=('Arial', 9))
        self.manual_connections_label.pack(pady=2)
        
        # Panel de comandos IA
        ai_frame = tk.LabelFrame(parent, text="🤖 Control de IA", 
                                bg='lightgray', font=('Arial', 10, 'bold'))
        ai_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(ai_frame, text="Comando:", bg='lightgray', font=('Arial', 9)).pack(anchor=tk.W, padx=5)
        self.command_entry = tk.Entry(ai_frame, width=30, font=('Arial', 10))
        self.command_entry.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Button(ai_frame, text="📤 Enviar", command=self.send_command, 
                 bg='green', fg='white', font=('Arial', 9, 'bold')).pack(pady=2)
        
        # Tabla de estructura
        table_frame = tk.LabelFrame(parent, text="🦴 Estructura del Esqueleto", 
                                   bg='lightgray', font=('Arial', 10, 'bold'))
        table_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        columns = ("Parte", "Tipo", "X", "Y", "Z")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings", height=12)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=60)
        
        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def setup_plot_panels(self, parent):
        """Configura los paneles de visualización"""
        self.canvas_3d = FigureCanvasTkAgg(self.fig_3d, master=parent)
        self.canvas_3d.get_tk_widget().grid(row=0, column=0, padx=2, pady=2, sticky="nsew")
        
        self.canvas_front = FigureCanvasTkAgg(self.fig_front, master=parent)
        self.canvas_front.get_tk_widget().grid(row=0, column=1, padx=2, pady=2, sticky="nsew")
        
        self.canvas_top = FigureCanvasTkAgg(self.fig_top, master=parent)
        self.canvas_top.get_tk_widget().grid(row=1, column=0, padx=2, pady=2, sticky="nsew")
        
        self.canvas_side = FigureCanvasTkAgg(self.fig_side, master=parent)
        self.canvas_side.get_tk_widget().grid(row=1, column=1, padx=2, pady=2, sticky="nsew")
        
        parent.grid_rowconfigure(0, weight=1)
        parent.grid_rowconfigure(1, weight=1)
        parent.grid_columnconfigure(0, weight=1)
        parent.grid_columnconfigure(1, weight=1)
    
    def toggle_manual_tracing(self):
        """Activa/desactiva el modo de trazado manual"""
        self.tracing_tool.toggle_tracing_mode()
        
        if self.tracing_tool.tracing_mode:
            self.trace_button.config(text="🖊️ TRAZADO ACTIVO", bg='red')
            self.trace_status_label.config(text="Trazado: ACTIVO", fg='green')
        else:
            self.trace_button.config(text="🖊️ REALIZAR TRAZOS", bg='lime')
            self.trace_status_label.config(text="Trazado: INACTIVO", fg='red')
        
        self.update_manual_connections_count()
    
    def clear_manual_traces(self):
        """Limpia todos los trazos manuales"""
        self.skeleton.clear_manual_connections()
        self.update_plots()
        self.update_manual_connections_count()
        messagebox.showinfo("Trazos Limpiados", "Todas las conexiones manuales han sido eliminadas")
    
    def undo_last_trace(self):
        """Deshace el último trazo manual"""
        if self.skeleton.manual_connections:
            removed = self.skeleton.manual_connections.pop()
            self.update_plots()
            self.update_manual_connections_count()
            messagebox.showinfo("Trazo Deshecho", f"Conexión {removed.parent} -> {removed.child} eliminada")
        else:
            messagebox.showwarning("Sin Trazos", "No hay trazos manuales para deshacer")
    
    def save_manual_traces(self):
        """Guarda los trazos manuales"""
        if not self.skeleton.manual_connections:
            messagebox.showwarning("Sin Trazos", "No hay trazos manuales para guardar")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")],
            title="Guardar trazos manuales"
        )
        
        if filename:
            traces_data = {
                "manual_connections": [(c.parent, c.child) for c in self.skeleton.manual_connections],
                "total_traces": len(self.skeleton.manual_connections)
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(traces_data, f, indent=4, ensure_ascii=False)
            
            messagebox.showinfo("Trazos Guardados", f"Trazos guardados en {os.path.basename(filename)}")
    
    def load_manual_traces(self):
        """Carga trazos manuales desde archivo"""
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json")],
            title="Cargar trazos manuales"
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    traces_data = json.load(f)
                
                # Limpiar trazos existentes
                self.skeleton.clear_manual_connections()
                
                # Cargar nuevos trazos
                for parent, child in traces_data.get("manual_connections", []):
                    self.skeleton.add_connection(parent, child, "manual")
                
                self.update_plots()
                self.update_manual_connections_count()
                
                total = traces_data.get("total_traces", 0)
                messagebox.showinfo("Trazos Cargados", f"{total} trazos manuales cargados")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar trazos: {e}")
    
    def update_manual_connections_count(self):
        """Actualiza el contador de conexiones manuales"""
        count = len(self.skeleton.manual_connections)
        self.manual_connections_label.config(text=f"Conexiones manuales: {count}")
    
    def create_steve_structure(self):
        """Crea la estructura básica de Steve"""
        # Limpiar estructura existente
        self.skeleton = SkeletonStructure()
        
        # Crear puntos del esqueleto
        points_data = [
            ("body", 0, 12, 0, "pivot"),
            ("head", 0, 24, 0, "pivot"),
            ("right_arm", -6, 22, 0, "pivot"),
            ("left_arm", 6, 22, 0, "pivot"),
            ("right_leg", -2, 12, 0, "pivot"),
            ("left_leg", 2, 12, 0, "pivot"),
            ("bend_body", 0, 18, 0, "bend"),
            ("bend_right_arm", -6, 16, 0, "bend"),
            ("bend_left_arm", 6, 16, 0, "bend"),
            ("bend_right_leg", -2, 6, 0, "bend"),
            ("bend_left_leg", 2, 6, 0, "bend")
        ]
        
        for name, x, y, z, point_type in points_data:
            point = SkeletonPoint(name, x, y, z, point_type)
            self.skeleton.add_point(point)
        
        # Crear conexiones automáticas básicas
        connections = [
            ("body", "head"),
            ("body", "right_arm"),
            ("body", "left_arm"),
            ("body", "right_leg"),
            ("body", "left_leg"),
            ("body", "bend_body"),
            ("right_arm", "bend_right_arm"),
            ("left_arm", "bend_left_arm"),
            ("right_leg", "bend_right_leg"),
            ("left_leg", "bend_left_leg")
        ]
        
        for parent, child in connections:
            self.skeleton.add_connection(parent, child, "auto")
        
        # Crear frame actual
        self.current_frame = {}
        for name, point in self.skeleton.points.items():
            self.current_frame[name] = {
                "coords": [point.x, point.y, point.z],
                "angle_x": 0, "angle_y": 0, "angle_z": 0,
                "type": point.point_type
            }
        
        self.update_table()
        self.update_plots()
        self.update_manual_connections_count()
        
        self.info_label.config(text="✅ Estructura de Steve creada\n🔴 Pivotes rojos - 🟡 Bends amarillos\n🖊️ Usa 'Realizar Trazos' para conexiones manuales")
    
    def update_table(self):
        """Actualiza la tabla con la estructura actual"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Agregar puntos
        for name, point in self.skeleton.points.items():
            emoji = "🔴" if point.point_type == "pivot" else "🟡"
            self.tree.insert("", "end", values=(
                f"{emoji} {name}",
                point.point_type.upper(),
                f"{point.x:.1f}",
                f"{point.y:.1f}",
                f"{point.z:.1f}"
            ))
    
    def update_plots(self):
        """Actualiza todas las visualizaciones"""
        if not self.skeleton.points:
            return
        
        # Limpiar plots
        for ax in [self.ax_3d, self.ax_front, self.ax_top, self.ax_side]:
            ax.clear()
            ax.set_facecolor('black')
        
        # Reconfigurar ejes
        self.ax_3d.set_xlim(-15, 15)
        self.ax_3d.set_ylim(-15, 15)
        self.ax_3d.set_zlim(0, 30)
        self.ax_3d.set_xlabel('X', color='white')
        self.ax_3d.set_ylabel('Y', color='white')
        self.ax_3d.set_zlabel('Z', color='white')
        
        self.ax_front.set_xlim(-15, 15)
        self.ax_front.set_ylim(0, 30)
        self.ax_front.set_xlabel('X', color='white')
        self.ax_front.set_ylabel('Y', color='white')
        self.ax_front.grid(True, color='gray', alpha=0.3)
        
        self.ax_top.set_xlim(-15, 15)
        self.ax_top.set_ylim(-15, 15)
        self.ax_top.set_xlabel('X', color='white')
        self.ax_top.set_ylabel('Z', color='white')
        self.ax_top.grid(True, color='gray', alpha=0.3)
        
        self.ax_side.set_xlim(-15, 15)
        self.ax_side.set_ylim(0, 30)
        self.ax_side.set_xlabel('Z', color='white')
        self.ax_side.set_ylabel('Y', color='white')
        self.ax_side.grid(True, color='gray', alpha=0.3)
        
        # Dibujar puntos
        for name, point in self.skeleton.points.items():
            color = 'red' if point.point_type == 'pivot' else 'yellow'
            size = 12 if point.point_type == 'pivot' else 10
            
            # Vista 3D
            self.ax_3d.scatter([point.x], [point.y], [point.z], c=color, s=size*10)
            
            # Vista frontal (X-Y)
            self.ax_front.scatter([point.x], [point.y], c=color, s=size*10)
            
            # Vista superior (X-Z)
            self.ax_top.scatter([point.x], [point.z], c=color, s=size*10)
            
            # Vista lateral (Z-Y)
            self.ax_side.scatter([point.z], [point.y], c=color, s=size*10)
        
        # Dibujar conexiones (automáticas y manuales)
        all_connections = self.skeleton.get_all_connections()
        
        for connection in all_connections:
            if connection.parent in self.skeleton.points and connection.child in self.skeleton.points:
                parent_point = self.skeleton.points[connection.parent]
                child_point = self.skeleton.points[connection.child]
                
                # Color diferente para conexiones manuales
                line_color = 'cyan' if connection.connection_type == 'manual' else 'white'
                line_width = 4 if connection.connection_type == 'manual' else 2
                
                # Vista 3D
                self.ax_3d.plot([parent_point.x, child_point.x], 
                               [parent_point.y, child_point.y], 
                               [parent_point.z, child_point.z], 
                               color=line_color, linewidth=line_width)
                
                # Vista frontal (X-Y)
                self.ax_front.plot([parent_point.x, child_point.x], 
                                  [parent_point.y, child_point.y], 
                                  color=line_color, linewidth=line_width)
                
                # Vista superior (X-Z)
                self.ax_top.plot([parent_point.x, child_point.x], 
                                [parent_point.z, child_point.z], 
                                color=line_color, linewidth=line_width)
                
                # Vista lateral (Z-Y)
                self.ax_side.plot([parent_point.z, child_point.z], 
                                 [parent_point.y, child_point.y], 
                                 color=line_color, linewidth=line_width)
        
        # Títulos
        self.ax_3d.set_title("Vista 3D - Trazado Manual Disponible", color='white', fontsize=12, fontweight='bold')
        self.ax_front.set_title("Vista Frontal (X-Y)", color='white', fontsize=10)
        self.ax_top.set_title("Vista Superior (X-Z)", color='white', fontsize=10)
        self.ax_side.set_title("Vista Lateral (Z-Y)", color='white', fontsize=10)
        
        # Redibujar
        self.canvas_3d.draw()
        self.canvas_front.draw()
        self.canvas_top.draw()
        self.canvas_side.draw()
    
    def create_new_frame(self):
        """Crea un nuevo frame"""
        if not self.skeleton.points:
            messagebox.showwarning("Advertencia", "Primero crea una estructura")
            return
        
        messagebox.showinfo("Nuevo Frame", "Frame creado. Usa las herramientas de trazado para modificar conexiones.")
    
    def save_frame(self):
        """Guarda el frame actual"""
        if not self.current_frame:
            messagebox.showwarning("Advertencia", "No hay frame para guardar")
            return
        
        frame_files = [f for f in os.listdir(self.frames_dir) if f.endswith('.json')]
        frame_number = len(frame_files) + 1
        
        filename = os.path.join(self.frames_dir, f"frame_{frame_number:03d}.json")
        
        # Incluir información de conexiones manuales
        frame_data = {
            "frame_data": self.current_frame,
            "manual_connections": [(c.parent, c.child) for c in self.skeleton.manual_connections],
            "skeleton_structure": self.skeleton.to_dict()
        }
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(frame_data, f, indent=4, ensure_ascii=False)
            
            messagebox.showinfo("Éxito", f"Frame guardado como {os.path.basename(filename)}")
        except Exception as e:
            messagebox.showerror("Error", f"Error al guardar frame: {e}")
    
    def load_structure(self):
        """Carga una estructura desde archivo"""
        filename = filedialog.askopenfilename(
            initialdir=self.structure_dir,
            title="Seleccionar estructura",
            filetypes=[("JSON files", "*.json")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                # Si es un frame completo, extraer la estructura
                if "skeleton_structure" in data:
                    structure_data = data["skeleton_structure"]
                    self.skeleton.from_dict(structure_data)
                    
                    # Cargar conexiones manuales si existen
                    if "manual_connections" in data:
                        for parent, child in data["manual_connections"]:
                            self.skeleton.add_connection(parent, child, "manual")
                else:
                    # Es una estructura simple
                    self.skeleton.from_dict(data)
                
                # Actualizar frame actual
                self.current_frame = {}
                for name, point in self.skeleton.points.items():
                    self.current_frame[name] = {
                        "coords": [point.x, point.y, point.z],
                        "angle_x": 0, "angle_y": 0, "angle_z": 0,
                        "type": point.point_type
                    }
                
                self.update_table()
                self.update_plots()
                self.update_manual_connections_count()
                
                messagebox.showinfo("Éxito", f"Estructura cargada desde {os.path.basename(filename)}")
                
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar estructura: {e}")
    
    def play_animation(self):
        """Reproduce animación (placeholder)"""
        messagebox.showinfo("Animación", "Función de animación en desarrollo")
    
    def send_command(self):
        """Envía comando a la IA (placeholder)"""
        command = self.command_entry.get().strip()
        if command:
            messagebox.showinfo("Comando IA", f"Comando '{command}' procesado")
            self.command_entry.delete(0, tk.END)
    
    def start_ai_learning(self):
        """Inicia el sistema de IA (placeholder)"""
        messagebox.showinfo("IA", "Sistema de IA en desarrollo")
    
    def show_debug_info(self):
        """Muestra información de debug"""
        debug_window = tk.Toplevel(self.root)
        debug_window.title("🔍 Información de Debug")
        debug_window.geometry("600x500")
        debug_window.configure(bg='black')
        
        text_frame = tk.Frame(debug_window)
        text_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        text_widget = tk.Text(text_frame, bg='black', fg='white', font=('Courier', 10))
        scrollbar = tk.Scrollbar(text_frame, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.configure(yscrollcommand=scrollbar.set)
        
        text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Información de debug
        debug_info = "=== INFORMACIÓN DE DEBUG - TRAZADO MANUAL ===\n\n"
        
        debug_info += f"PUNTOS DEL ESQUELETO ({len(self.skeleton.points)}):\n"
        for name, point in self.skeleton.points.items():
            debug_info += f"  {point.point_type.upper()} {name}: X={point.x}, Y={point.y}, Z={point.z}\n"
        
        debug_info += f"\nCONEXIONES AUTOMÁTICAS ({len(self.skeleton.connections)}):\n"
        for conn in self.skeleton.connections:
            debug_info += f"  {conn.parent} -> {conn.child} ({conn.connection_type})\n"
        
        debug_info += f"\nCONEXIONES MANUALES ({len(self.skeleton.manual_connections)}):\n"
        for conn in self.skeleton.manual_connections:
            debug_info += f"  {conn.parent} -> {conn.child} ({conn.connection_type})\n"
        
        debug_info += f"\nESTADO DEL TRAZADO:\n"
        debug_info += f"  Modo activo: {self.tracing_tool.tracing_mode}\n"
        debug_info += f"  Puntos seleccionados: {self.tracing_tool.selected_points}\n"
        
        debug_info += f"\nINSTRUCCIONES DE USO:\n"
        debug_info += f"  1. Haz clic en 'REALIZAR TRAZOS' para activar el modo\n"
        debug_info += f"  2. Haz clic en dos puntos en cualquier vista para conectarlos\n"
        debug_info += f"  3. Las conexiones manuales aparecen en color CIAN\n"
        debug_info += f"  4. Usa 'Limpiar Trazos' para eliminar conexiones manuales\n"
        
        text_widget.insert(tk.END, debug_info)
        text_widget.config(state=tk.DISABLED)

def main():
    """Función principal"""
    root = tk.Tk()
    app = SkeletonVisualizer(root)
    root.mainloop()

if __name__ == "__main__":
    main()
