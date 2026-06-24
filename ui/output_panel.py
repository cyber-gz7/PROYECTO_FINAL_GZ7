import customtkinter as ctk

class OutputPanel(ctk.CTkFrame):
    def __init__(self, master):
        # Hacemos que el fondo se fusione con la ventana principal
        super().__init__(master, fg_color="transparent")
        
        # Título
        self.title_label = ctk.CTkLabel(self, text="Resultados y Visualización", font=("Arial", 16, "bold"))
        self.title_label.pack(pady=15, padx=10)
        
        # Área de texto (Consola de resultados)
        self.result_textbox = ctk.CTkTextbox(self, font=("Consolas", 13))
        self.result_textbox.pack(pady=10, padx=10, expand=True, fill="both")
        
        # Mensaje de bienvenida inicial
        self.result_textbox.insert("0.0", "Esperando datos para ordenar...\n\n")
        # Deshabilitamos la escritura manual
        self.result_textbox.configure(state="disabled")
        
    def show_results(self, algorithm_name, original_data, sorted_data, time_ms=0):
        """Método que llamarán para mostrar los resultados en pantalla"""
        
        # Habilitar para escribir, borrar e insertar nuevo contenido
        self.result_textbox.configure(state="normal")
        self.result_textbox.delete("0.0", "end")
        
        texto_resultado = f"--- RESULTADOS ---\n"
        texto_resultado += f"Algoritmo utilizado: {algorithm_name}\n"
        texto_resultado += f"Tiempo de ejecución: {time_ms} ms\n\n"
        texto_resultado += f"📌 Datos Originales ({len(original_data)} elementos):\n{original_data}\n\n"
        texto_resultado += f"✅ Datos Ordenados:\n{sorted_data}\n"
        
        self.result_textbox.insert("end", texto_resultado)
        self.result_textbox.configure(state="disabled")
