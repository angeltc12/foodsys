import tkinter as tk
from tkinter import messagebox

class MenuModule:

    def __init__(self, parent, crear_campo, crear_botones):
        self.parent = parent
        self.crear_campo = crear_campo
        self.crear_botones = crear_botones
        self.init_ui()

    def init_ui(self):

        container = tk.Frame(self.parent, bg="#f4f4f4")
        container.pack(pady=10)

        tk.Label(container, text="Menú de Platillos",
                 font=("Arial", 14, "bold"),
                 bg="#f4f4f4",
                 fg="#1e8449").grid(row=0, columnspan=2, pady=10)

        self.entries = {
            "pla": self.crear_campo(container, "Nombre Platillo:", 1),
            "cat": self.crear_campo(container, "Categoría:", 2),
            "pre": self.crear_campo(container, "Precio:", 3),
            "tie": self.crear_campo(container, "Tiempo Prep:", 4),
            "ale": self.crear_campo(container, "Alérgenos:", 5)
        }

        tk.Label(container, text="Ingredientes:", bg="#f4f4f4").grid(row=6, column=0)
        self.desc = tk.Text(container, width=30, height=3)
        self.desc.grid(row=6, column=1)

        self.crear_botones(self.parent, self.save, self.clear)

    def save(self):
        messagebox.showinfo("Menú", "Platillo agregado")

    def clear(self):
        for e in self.entries.values():
            e.delete(0, tk.END)
        self.desc.delete("1.0", tk.END)