import tkinter as tk
from tkinter import messagebox

class InventarioModule:

    def __init__(self, parent, crear_campo, crear_botones):
        self.parent = parent
        self.crear_campo = crear_campo
        self.crear_botones = crear_botones
        self.init_ui()

    def init_ui(self):

        container = tk.Frame(self.parent, bg="#f4f4f4")
        container.pack(pady=10)

        tk.Label(container, text="Inventario",
                 font=("Arial", 14, "bold"),
                 bg="#f4f4f4",
                 fg="#1e8449").grid(row=0, columnspan=2, pady=10)

        self.entries = {
            "ing": self.crear_campo(container, "Ingrediente:", 1),
            "uni": self.crear_campo(container, "Unidad:", 2),
            "stock": self.crear_campo(container, "Stock mínimo:", 3),
            "pro": self.crear_campo(container, "Proveedor:", 4),
            "cad": self.crear_campo(container, "Caducidad:", 5)
        }

        self.crear_botones(self.parent, self.save, self.clear)

    def save(self):
        messagebox.showinfo("Inventario", "Stock actualizado")

    def clear(self):
        for e in self.entries.values():
            e.delete(0, tk.END)