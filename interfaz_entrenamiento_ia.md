# Diseño de Interfaz para Entrenamiento de IA

## 🎮 Interfaz Principal de Entrenamiento

### Layout General

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ 🧠 MINECRAFT AI TRAINER - Sistema de Aprendizaje por Refuerzo               │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                             │
│ ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────────────────┐   │
│ │   COMANDO       │  │   GENERACIÓN    │  │      FEEDBACK               │   │
│ │                 │  │                 │  │                             │   │
│ │ [caminar rápido]│  │ [GENERAR] 🎬    │  │ ⭐⭐⭐⭐⭐                    │   │
│ │                 │  │                 │  │                             │   │
│ │ Historial:      │  │ Estado: ✅      │  │ Aspectos específicos:       │   │
│ │ • correr        │  │ Progreso: 73%   │  │ □ Fluidez                   │   │
│ │ • saltar        │  │                 │  │ □ Realismo                  │   │
│ │ • bailar        │  │                 │  │ □ Creatividad               │   │
│ └─────────────────┘  └─────────────────┘  └─────────────────────────────┘   │
│                                                                             │
│ ┌─────────────────────────────────────────────────────────────────────────┐ │
│ │                    VISUALIZACIÓN DE ANIMACIÓN                          │ │
│ │                                                                         │ │
│ │  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐      │ │
│ │  │   Vista 3D  │ │   Frontal   │ │  Superior   │ │   Lateral   │      │ │
│ │  │             │ │             │ │             │ │             │      │ │
│ │  │     🧍      │ │     🧍      │ │     ⭕      │ │     🧍      │      │ │
│ │  │             │ │             │ │             │ │             │      │ │
│ │  └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘      │ │
│ │                                                                         │ │
│ │  [◀◀] [▶] [⏸] [▶▶] Frame: 15/30  Velocidad: 1.0x                     │ │
│ └─────────────────────────────────────────────────────────────────────────┘ │
│                                                                             │
│ ┌─────────────────────────────────────────────────────────────────────────┐ │
│ │                      MÉTRICAS DE APRENDIZAJE                           │ │
│ │                                                                         │ │
│ │ Sesión Actual: 🎯 85% satisfacción  📈 +12% mejora  🔄 23 iteraciones │ │
│ │                                                                         │ │
│ │ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌─────────────┐      │ │
│ │ │ Recompensa  │ │ Exploración │ │ Calidad     │ │ Diversidad  │      │ │
│ │ │    📊       │ │    📊       │ │    📊       │ │    📊       │      │ │
│ │ │   0.78      │ │   0.23      │ │   0.82      │ │   0.67      │      │ │
│ │ └─────────────┘ └─────────────┘ └─────────────┘ └─────────────┘      │ │
│ └─────────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘
```

## 🎯 Componentes de la Interfaz

### 1. Panel de Comando y Control

```python
class CommandControlPanel(tk.Frame):
    """Panel principal para comandos y control del entrenamiento"""
    
    def __init__(self, parent, ai_trainer):
        super().__init__(parent)
        self.ai_trainer = ai_trainer
        self.setup_ui()
        
    def setup_ui(self):
        # Campo de entrada de comando
        self.command_frame = tk.Frame(self)
        self.command_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(self.command_frame, text="🎬 Comando:", 
                font=('Arial', 12, 'bold')).pack(anchor=tk.W)
        
        self.command_entry = tk.Entry(self.command_frame, 
                                    font=('Arial', 11),
                                    width=30)
        self.command_entry.pack(fill=tk.X, pady=2)
        self.command_entry.bind('<Return>', self.on_generate_animation)
        
        # Botones de acción
        self.button_frame = tk.Frame(self.command_frame)
        self.button_frame.pack(fill=tk.X, pady=5)
        
        self.generate_btn = tk.Button(self.button_frame, 
                                    text="🎬 GENERAR",
                                    command=self.on_generate_animation,
                                    bg='lime', font=('Arial', 10, 'bold'))
        self.generate_btn.pack(side=tk.LEFT, padx=2)
        
        self.surprise_btn = tk.Button(self.button_frame,
                                    text="🎲 SORPRÉNDEME",
                                    command=self.on_surprise_animation,
                                    bg='orange', font=('Arial', 10))
        self.surprise_btn.pack(side=tk.LEFT, padx=2)
        
        self.compare_btn = tk.Button(self.button_frame,
                                   text="⚖️ COMPARAR",
                                   command=self.on_compare_animations,
                                   bg='cyan', font=('Arial', 10))
        self.compare_btn.pack(side=tk.LEFT, padx=2)
        
        # Historial de comandos
        self.setup_command_history()
        
    def setup_command_history(self):
        history_frame = tk.Frame(self)
        history_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        tk.Label(history_frame, text="📜 Historial Reciente:",
                font=('Arial', 10, 'bold')).pack(anchor=tk.W)
        
        self.history_listbox = tk.Listbox(history_frame, height=6,
                                        font=('Arial', 9))
        self.history_listbox.pack(fill=tk.BOTH, expand=True)
        self.history_listbox.bind('<Double-Button-1>', self.on_history_select)
        
        # Scrollbar para historial
        scrollbar = tk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_listbox.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=self.history_listbox.yview)
```

### 2. Panel de Feedback Inteligente

```python
class IntelligentFeedbackPanel(tk.Frame):
    """Panel avanzado para feedback del usuario"""
    
    def __init__(self, parent, ai_trainer):
        super().__init__(parent)
        self.ai_trainer = ai_trainer
        self.current_animation = None
        self.feedback_data = {}
        self.setup_ui()
        
    def setup_ui(self):
        # Título
        title_label = tk.Label(self, text="🎯 FEEDBACK INTELIGENTE",
                             font=('Arial', 12, 'bold'),
                             fg='blue')
        title_label.pack(pady=5)
        
        # Rating general con estrellas
        self.setup_star_rating()
        
        # Feedback específico por aspectos
        self.setup_aspect_feedback()
        
        # Comparación A/B
        self.setup_comparison_mode()
        
        # Comentarios textuales
        self.setup_text_feedback()
        
        # Botones de acción
        self.setup_action_buttons()
        
    def setup_star_rating(self):
        """Sistema de calificación por estrellas"""
        star_frame = tk.Frame(self)
        star_frame.pack(pady=10)
        
        tk.Label(star_frame, text="Calificación General:",
                font=('Arial', 10, 'bold')).pack()
        
        self.star_frame = tk.Frame(star_frame)
        self.star_frame.pack(pady=5)
        
        self.star_buttons = []
        self.star_rating = tk.IntVar(value=0)
        
        for i in range(1, 6):
            star_btn = tk.Button(self.star_frame,
                               text="⭐",
                               font=('Arial', 16),
                               command=lambda x=i: self.set_star_rating(x),
                               relief=tk.FLAT,
                               bg='lightgray')
            star_btn.pack(side=tk.LEFT, padx=2)
            self.star_buttons.append(star_btn)
    
    def setup_aspect_feedback(self):
        """Feedback específico por aspectos"""
        aspect_frame = tk.LabelFrame(self, text="📊 Aspectos Específicos",
                                   font=('Arial', 10, 'bold'))
        aspect_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.aspect_vars = {}
        aspects = [
            ('fluidez', 'Fluidez del movimiento'),
            ('realismo', 'Realismo biomecánico'),
            ('creatividad', 'Creatividad e innovación'),
            ('coherencia', 'Coherencia temporal'),
            ('expresividad', 'Expresividad emocional')
        ]
        
        for aspect_key, aspect_name in aspects:
            frame = tk.Frame(aspect_frame)
            frame.pack(fill=tk.X, padx=5, pady=2)
            
            tk.Label(frame, text=aspect_name + ":",
                    font=('Arial', 9)).pack(side=tk.LEFT)
            
            var = tk.IntVar(value=3)  # Valor neutral por defecto
            self.aspect_vars[aspect_key] = var
            
            scale = tk.Scale(frame, from_=1, to=5, orient=tk.HORIZONTAL,
                           variable=var, length=150)
            scale.pack(side=tk.RIGHT)
    
    def setup_comparison_mode(self):
        """Modo de comparación A/B"""
        comparison_frame = tk.LabelFrame(self, text="⚖️ Comparación A/B",
                                       font=('Arial', 10, 'bold'))
        comparison_frame.pack(fill=tk.X, padx=5, pady=5)
        
        self.comparison_var = tk.StringVar(value="ninguna")
        
        options = [
            ("Esta animación es mejor", "mejor"),
            ("La anterior era mejor", "anterior"),
            ("Son similares", "similar"),
            ("No puedo decidir", "ninguna")
        ]
        
        for text, value in options:
            rb = tk.Radiobutton(comparison_frame, text=text,
                              variable=self.comparison_var,
                              value=value, font=('Arial', 9))
            rb.pack(anchor=tk.W, padx=10)
    
    def setup_text_feedback(self):
        """Comentarios textuales del usuario"""
        text_frame = tk.LabelFrame(self, text="💬 Comentarios",
                                 font=('Arial', 10, 'bold'))
        text_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self.comment_text = tk.Text(text_frame, height=4,
                                  font=('Arial', 9),
                                  wrap=tk.WORD)
        self.comment_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Sugerencias automáticas
        suggestions_frame = tk.Frame(text_frame)
        suggestions_frame.pack(fill=tk.X, padx=5, pady=2)
        
        tk.Label(suggestions_frame, text="💡 Sugerencias rápidas:",
                font=('Arial', 8)).pack(side=tk.LEFT)
        
        quick_comments = [
            "Muy fluido", "Demasiado rígido", "Me gusta el estilo",
            "Más expresivo", "Menos exagerado", "Perfecto así"
        ]
        
        for comment in quick_comments:
            btn = tk.Button(suggestions_frame, text=comment,
                          font=('Arial', 7),
                          command=lambda c=comment: self.add_quick_comment(c))
            btn.pack(side=tk.LEFT, padx=1)
```

### 3. Dashboard de Métricas en Tiempo Real

```python
class RealTimeDashboard(tk.Frame):
    """Dashboard que muestra métricas de aprendizaje en tiempo real"""
    
    def __init__(self, parent, ai_trainer):
        super().__init__(parent)
        self.ai_trainer = ai_trainer
        self.setup_ui()
        self.start_real_time_updates()
        
    def setup_ui(self):
        # Título del dashboard
        title_label = tk.Label(self, text="📊 MÉTRICAS DE APRENDIZAJE",
                             font=('Arial', 12, 'bold'),
                             fg='darkblue')
        title_label.pack(pady=5)
        
        # Métricas principales
        self.setup_main_metrics()
        
        # Gráficos de progreso
        self.setup_progress_charts()
        
        # Estadísticas de sesión
        self.setup_session_stats()
        
    def setup_main_metrics(self):
        """Métricas principales en tiempo real"""
        metrics_frame = tk.Frame(self)
        metrics_frame.pack(fill=tk.X, padx=5, pady=5)
        
        # Crear widgets para métricas clave
        self.metric_widgets = {}
        
        metrics = [
            ('reward', 'Recompensa Promedio', '0.00', 'green'),
            ('exploration', 'Tasa de Exploración', '0%', 'orange'),
            ('quality', 'Calidad Promedio', '0.00', 'blue'),
            ('diversity', 'Diversidad', '0.00', 'purple')
        ]
        
        for i, (key, label, initial_value, color) in enumerate(metrics):
            frame = tk.Frame(metrics_frame, relief=tk.RAISED, bd=1)
            frame.grid(row=0, column=i, padx=5, pady=5, sticky='ew')
            
            tk.Label(frame, text=label, font=('Arial', 9, 'bold')).pack()
            
            value_label = tk.Label(frame, text=initial_value,
                                 font=('Arial', 14, 'bold'),
                                 fg=color)
            value_label.pack()
            
            self.metric_widgets[key] = value_label
        
        # Configurar grid weights
        for i in range(len(metrics)):
            metrics_frame.grid_columnconfigure(i, weight=1)
    
    def setup_progress_charts(self):
        """Gráficos de progreso usando matplotlib"""
        try:
            import matplotlib.pyplot as plt
            from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
            
            chart_frame = tk.LabelFrame(self, text="📈 Progreso de Aprendizaje",
                                      font=('Arial', 10, 'bold'))
            chart_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
            
            # Crear figura de matplotlib
            self.fig, (self.ax1, self.ax2) = plt.subplots(1, 2, figsize=(10, 4))
            self.fig.patch.set_facecolor('white')
            
            # Configurar subplots
            self.ax1.set_title('Recompensa por Episodio')
            self.ax1.set_xlabel('Episodio')
            self.ax1.set_ylabel('Recompensa')
            
            self.ax2.set_title('Pérdida de Entrenamiento')
            self.ax2.set_xlabel('Iteración')
            self.ax2.set_ylabel('Pérdida')
            
            # Integrar con tkinter
            self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
            self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            
        except ImportError:
            # Fallback si matplotlib no está disponible
            tk.Label(chart_frame, 
                    text="📈 Gráficos requieren matplotlib\npip install matplotlib",
                    font=('Arial', 10)).pack(expand=True)
    
    def update_metrics(self):
        """Actualiza todas las métricas en tiempo real"""
        if hasattr(self.ai_trainer, 'get_current_metrics'):
            metrics = self.ai_trainer.get_current_metrics()
            
            # Actualizar widgets de métricas
            for key, widget in self.metric_widgets.items():
                if key in metrics:
                    value = metrics[key]
                    if key == 'exploration':
                        widget.config(text=f"{value:.1%}")
                    else:
                        widget.config(text=f"{value:.2f}")
            
            # Actualizar gráficos si están disponibles
            if hasattr(self, 'canvas'):
                self.update_charts(metrics)
    
    def update_charts(self, metrics):
        """Actualiza los gráficos de progreso"""
        try:
            # Obtener datos históricos
            reward_history = self.ai_trainer.get_reward_history()
            loss_history = self.ai_trainer.get_loss_history()
            
            # Limpiar y actualizar gráficos
            self.ax1.clear()
            self.ax2.clear()
            
            if reward_history:
                self.ax1.plot(reward_history, 'b-', linewidth=2)
                self.ax1.set_title('Recompensa por Episodio')
                self.ax1.set_xlabel('Episodio')
                self.ax1.set_ylabel('Recompensa')
                self.ax1.grid(True, alpha=0.3)
            
            if loss_history:
                self.ax2.plot(loss_history, 'r-', linewidth=2)
                self.ax2.set_title('Pérdida de Entrenamiento')
                self.ax2.set_xlabel('Iteración')
                self.ax2.set_ylabel('Pérdida')
                self.ax2.grid(True, alpha=0.3)
            
            self.canvas.draw()
            
        except Exception as e:
            print(f"Error actualizando gráficos: {e}")
    
    def start_real_time_updates(self):
        """Inicia actualizaciones en tiempo real"""
        self.update_metrics()
        self.after(1000, self.start_real_time_updates)  # Actualizar cada segundo
```

### 4. Panel de Configuración Avanzada

```python
class AdvancedConfigPanel(tk.Frame):
    """Panel para configuración avanzada del sistema de IA"""
    
    def __init__(self, parent, ai_trainer):
        super().__init__(parent)
        self.ai_trainer = ai_trainer
        self.setup_ui()
        
    def setup_ui(self):
        # Notebook para organizar configuraciones
        notebook = ttk.Notebook(self)
        notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Pestaña de parámetros de aprendizaje
        learning_frame = ttk.Frame(notebook)
        notebook.add(learning_frame, text="🧠 Aprendizaje")
        self.setup_learning_config(learning_frame)
        
        # Pestaña de generación
        generation_frame = ttk.Frame(notebook)
        notebook.add(generation_frame, text="🎬 Generación")
        self.setup_generation_config(generation_frame)
        
        # Pestaña de evaluación
        evaluation_frame = ttk.Frame(notebook)
        notebook.add(evaluation_frame, text="📊 Evaluación")
        self.setup_evaluation_config(evaluation_frame)
        
    def setup_learning_config(self, parent):
        """Configuración de parámetros de aprendizaje"""
        # Learning rate
        lr_frame = tk.Frame(parent)
        lr_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(lr_frame, text="Tasa de Aprendizaje:",
                font=('Arial', 10)).pack(side=tk.LEFT)
        
        self.lr_var = tk.DoubleVar(value=0.001)
        lr_scale = tk.Scale(lr_frame, from_=0.0001, to=0.01,
                          resolution=0.0001, orient=tk.HORIZONTAL,
                          variable=self.lr_var, length=200)
        lr_scale.pack(side=tk.RIGHT)
        
        # Epsilon (exploración)
        epsilon_frame = tk.Frame(parent)
        epsilon_frame.pack(fill=tk.X, padx=5, pady=5)
        
        tk.Label(epsilon_frame, text="Tasa de Exploración:",
                font=('Arial', 10)).pack(side=tk.LEFT)
        
        self.epsilon_var = tk.DoubleVar(value=0.1)
        epsilon_scale = tk.Scale(epsilon_frame, from_=0.01, to=1.0,
                               resolution=0.01, orient=tk.HORIZONTAL,
                               variable=self.epsilon_var, length=200)
        epsilon_scale.pack(side=tk.RIGHT)
        
        # Botón para aplicar cambios
        apply_btn = tk.Button(parent, text="✅ Aplicar Cambios",
                            command=self.apply_learning_config,
                            bg='lightgreen', font=('Arial', 10, 'bold'))
        apply_btn.pack(pady=10)
```

## 🎨 Flujo de Interacción del Usuario

### Secuencia Típica de Entrenamiento

```mermaid
graph TD
    A[Usuario ingresa comando] --> B[Sistema genera animación]
    B --> C[Usuario ve animación en 4 vistas]
    C --> D[Usuario da feedback detallado]
    D --> E[Sistema calcula recompensa]
    E --> F[Agente RL aprende]
    F --> G[Métricas se actualizan]
    G --> H{¿Continuar entrenando?}
    H -->|Sí| A
    H -->|No| I[Guardar progreso]
    
    D --> J[Feedback específico por aspecto]
    D --> K[Comparación con animación anterior]
    D --> L[Comentarios textuales]
    
    J --> E
    K --> E
    L --> E
```

### Modos de Entrenamiento

1. **Modo Exploración**: Sistema genera animaciones muy variadas
2. **Modo Refinamiento**: Sistema mejora animaciones conocidas
3. **Modo Comparativo**: Usuario elige entre 2-3 opciones
4. **Modo Automático**: Sistema entrena usando métricas automáticas
5. **Modo Creativo**: Sistema intenta combinaciones innovadoras

## 🚀 Características Avanzadas

### 1. Entrenamiento Colaborativo
- Múltiples usuarios pueden entrenar el mismo modelo
- Conocimiento compartido entre sesiones
- Votación democrática en casos de conflicto

### 2. Personalización Adaptativa
- El sistema aprende el estilo preferido de cada usuario
- Perfiles de usuario con preferencias específicas
- Recomendaciones personalizadas de comandos

### 3. Análisis Predictivo
- Predicción de satisfacción del usuario antes de mostrar animación
- Sugerencias proactivas de mejoras
- Detección temprana de problemas de calidad

### 4. Exportación de Conocimiento
- Exportar modelos entrenados
- Importar conocimiento de otros usuarios
- Backup y restauración de progreso

Esta interfaz proporcionará una experiencia de entrenamiento intuitiva y poderosa, permitiendo que el sistema de IA realmente aprenda y evolucione según las preferencias del usuario.