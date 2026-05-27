try:
    import customtkinter as cck
except ModuleNotFoundError:
    print("Paquete 'customtkinter' no encontrado. Instala las dependencias con: pip install -r requirements.txt")
    raise

from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime

# --- NUEVAS IMPORTACIONES PARA GRÁFICOS ---
try:
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
except ModuleNotFoundError:
    print("Paquete 'matplotlib' no encontrado. Instala las dependencias con: pip install -r requirements.txt")
    raise

cck.set_appearance_mode("Dark")
cck.set_default_color_theme("blue")

class AppContable(cck.CTk):
    def __init__(self):
        super().__init__()
        self.title("Sistema Contable Pro v1.0")
        self.geometry("1100x600")
        
        self.init_db()
        
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        self.crear_sidebar()
        self.crear_mo        winget install --id Git.Git -e --source wingetdulo_principal()
        self.cargar_datos()

    def init_db(self):
        self.conn = sqlite3.connect("contabilidad_pro.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS transacciones (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                fecha TEXT,
                tipo TEXT,
                categoria TEXT,
                monto REAL
            )
        """)
        self.conn.commit()

    def crear_sidebar(self):
        sidebar = cck.CTkFrame(self, width=200, corner_radius=0)
        sidebar.grid(row=0, column=0, sticky="nsew")
        
        titulo = cck.CTkLabel(sidebar, text="Finanzas GUI", font=cck.CTkFont(size=20, weight="bold"))
        titulo.pack(pady=20, padx=20)
        
        btn_reg = cck.CTkButton(sidebar, text="Panel de Control", fg_color="#1f538d")
        btn_reg.pack(pady=10, padx=20, fill="x")

    def crear_modulo_principal(self):
        # Contenedor principal dividido en 2 columnas (Izquierda: Formulario y Tabla / Derecha: Gráfico)
        self.main_frame = cck.CTkFrame(self, corner_radius=10)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=3) # Más espacio para la tabla
        self.main_frame.grid_columnconfigure(1, weight=2) # Espacio para el gráfico
        self.main_frame.grid_rowconfigure(1, weight=1)

        # --- COLUMNA 1: FORMULARIO Y TABLA ---
        form_frame = cck.CTkFrame(self.main_frame, fg_color="transparent")
        form_frame.grid(row=0, column=0, padx=20, pady=20, sticky="ew")
        
        self.txt_monto = cck.CTkEntry(form_frame, placeholder_text="Monto ($)", width=120)
        self.txt_monto.grid(row=0, column=0, padx=5)
        
        self.cb_tipo = cck.CTkComboBox(form_frame, values=["Ingreso", "Egreso"], width=120)
        self.cb_tipo.grid(row=0, column=1, padx=5)
        
        self.cb_cat = cck.CTkComboBox(form_frame, values=["Ventas", "Sueldos", "Servicios", "Otros"], width=120)
        self.cb_cat.grid(row=0, column=2, padx=5)
        
        btn_guardar = cck.CTkButton(form_frame, text="Registrar", command=self.guardar_transaccion, width=100)
        btn_guardar.grid(row=0, column=3, padx=5)
        
        # Tabla
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Treeview", background="#2a2d2e", foreground="white", fieldbackground="#2a2d2e", rowheight=25)
        style.map("Treeview", background=[('selected', '#1f538d')])
        
        self.tabla = ttk.Treeview(self.main_frame, columns=("ID", "Fecha", "Tipo", "Categoría", "Monto"), show="headings")
        for col in ["ID", "Fecha", "Tipo", "Categoría", "Monto ($)"]:
            self.tabla.heading(col.split()[0], text=col)
            self.tabla.column(col.split()[0], width=90, anchor="center")
        
        self.tabla.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")

        # --- COLUMNA 2: ESPACIO PARA EL GRÁFICO ---
        self.chart_frame = cck.CTkFrame(self.main_frame, corner_radius=10, fg_color="#2a2d2e")
        self.chart_frame.grid(row=0, column=1, rowspan=2, padx=20, pady=20, sticky="nsew")
        
        # Título del gráfico
        lbl_grafico = cck.CTkLabel(self.chart_frame, text="Balance Mensual", font=cck.CTkFont(size=16, weight="bold"))
        lbl_grafico.pack(pady=10)

    def actualizar_grafico(self):
        """Consulta los totales y redibuja el gráfico de barras."""
        # Limpiar gráfico anterior si existe
        for widget in self.chart_frame.winfo_children():
            if isinstance(widget, FigureCanvasTkAgg):
                widget.get_tk_widget().destroy()
        
        # Consultar totales
        self.cursor.execute("SELECT tipo, SUM(monto) FROM transacciones GROUP BY tipo")
        datos = dict(self.cursor.fetchall())
        
        ingresos = datos.get("Ingreso", 0.0)
        egresos = datos.get("Egreso", 0.0)
        
        # Configurar figura de Matplotlib con estilo oscuro
        fig, ax = plt.subplots(figsize=(4, 4), facecolor="#2a2d2e")
        ax.set_facecolor("#2a2d2e")
        
        categorias = ['Ingresos', 'Egresos']
        valores = [ingresos, egresos]
        colores = ['#2ecc71', '#e74c3c'] # Verde y Rojo
        
        ax.bar(categorias, valores, color=colores, width=0.6)
        ax.tick_params(colors='white')
        ax.spines['bottom'].set_color('white')
        ax.spines['left'].set_color('white')
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        
        # Integrar en CustomTkinter
        canvas = FigureCanvasTkAgg(fig, master=self.chart_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill="both", expand=True, padx=10, pady=10)
        plt.close(fig) # Liberar memoria

    def guardar_transaccion(self):
        monto = self.txt_monto.get()
        tipo = self.cb_tipo.get()
        categoria = self.cb_cat.get()
        fecha = datetime.now().strftime("%Y-%m-%d")
        
        try:
            monto_float = float(monto)
            self.cursor.execute("INSERT INTO transacciones (fecha, tipo, categoria, monto) VALUES (?, ?, ?, ?)",
                                (fecha, tipo, categoria, monto_float))
            self.conn.commit()
            self.txt_monto.delete(0, 'end')
            self.cargar_datos()
        except ValueError:
            messagebox.showerror("Error", "Monto inválido.")

    def cargar_datos(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        self.cursor.execute("SELECT * FROM transacciones ORDER BY id DESC")
        for fila in self.cursor.fetchall():
            self.tabla.insert("", "end", values=fila)
        
        # Cada vez que cargamos datos, refrescamos el gráfico
        self.actualizar_grafico()

if __name__ == "__main__":
    app = AppContable()
    app.mainloop()
