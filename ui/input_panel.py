import customtkinter as ctk
# Aquí luego puedes importar la lógica:
# from logic.data_handler import ...
# from logic.sorting_algorithms import ...

class InputPanel(ctk.CTkFrame):
    def __init__(self, master):
        super().__init__(master)
        
        # Título del panel
        self.title_label = ctk.CTkLabel(self, text="Entrada y Controles", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=15, padx=10)
        
        # 1. Entrada manual de datos
        self.manual_label = ctk.CTkLabel(self, text="Ingreso Manual (separados por coma):")
        self.manual_label.pack(anchor="w", padx=20)
        
        self.manual_entry = ctk.CTkEntry(self, placeholder_text="Ej: 5, 2, 9, 1, 4")
        self.manual_entry.pack(pady=(0, 15), padx=20, fill="x")
        
        # 2. Carga desde archivo (Excel/TXT)
        self.file_label = ctk.CTkLabel(self, text="Cargar desde Archivo:")
        self.file_label.pack(anchor="w", padx=20)
        
        self.load_btn = ctk.CTkButton(self, text="📂 Buscar Excel/TXT", command=self.load_file)
        self.load_btn.pack(pady=(0, 20), padx=20, fill="x")
        
        # Label para mostrar qué archivo se cargó
        self.file_status_label = ctk.CTkLabel(self, text="Ningún archivo seleccionado", text_color="gray", font=("Arial", 10))
        self.file_status_label.pack(pady=(0, 20), padx=20)
        
        # 3. Selección de Método de Ordenamiento
        self.method_label = ctk.CTkLabel(self, text="Método de Ordenamiento:")
        self.method_label.pack(anchor="w", padx=20)
        
        # Aquí están los 5 métodos que vieron en clase (puedes cambiar los nombres)
        self.sort_method_combo = ctk.CTkComboBox(self, values=[
            "1. Bubble Sort (Burbuja)",
            "2. Selection Sort (Selección)",
            "3. Insertion Sort (Inserción)",
            "4. Merge Sort",
            "5. Quick Sort"
        ])
        self.sort_method_combo.pack(pady=(0, 25), padx=20, fill="x")
        
        # 4. Botón de Ejecución
        self.sort_btn = ctk.CTkButton(self, text="🚀 Ordenar Datos", fg_color="#28a745", hover_color="#218838", command=self.execute_sort)
        self.sort_btn.pack(pady=10, padx=20, fill="x", side="bottom")

    def load_file(self):
        """Espacio para que tu compañero implemente la lectura de archivos"""
        # Aquí se usará ctk.filedialog.askopenfilename para buscar el archivo
        print("Buscando archivo... (Pendiente de implementar)")
        self.file_status_label.configure(text="Archivo cargado: ejemplo.txt", text_color="white")

    def execute_sort(self):
        """Espacio para enlazar la UI con los algoritmos"""
        # Obtener los datos (del entry o del archivo)
        raw_data = self.manual_entry.get()
        method = self.sort_method_combo.get()
        
        print(f"Ejecutando {method} con los datos: {raw_data}")
        # Aquí enviarás los datos a logic.sorting_algorithms
        # Y luego mostrarás el resultado en el panel derecho:
        # self.master.output_panel.show_results(...)
