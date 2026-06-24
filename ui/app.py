import customtkinter as ctk
from ui.input_panel import InputPanel
from ui.output_panel import OutputPanel

class App(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configuración básica de la ventana
        self.title("Proyecto de Ordenamiento - GZ7")
        self.geometry("800x550")
        
        # Configuración del grid principal (1 fila, 2 columnas)
        # La columna 0 (izquierda) ocupará menos espacio que la 1 (derecha)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(0, weight=1)
        
        # Panel izquierdo: Entrada de datos y controles
        self.input_panel = InputPanel(self)
        self.input_panel.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        
        # Panel derecho: Visualización de resultados
        self.output_panel = OutputPanel(self)
        self.output_panel.grid(row=0, column=1, padx=(0, 10), pady=10, sticky="nsew")
