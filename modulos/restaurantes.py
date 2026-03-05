import tkinter as tk
from tkinter import messagebox

class RestaurantesModule:

    def __init__(self, parent, crear_campo, crear_botones):
        self.parent = parent
        self.crear_campo = crear_campo
        self.crear_botones = crear_botones
        self.init_ui()

    def init_ui(self):
        container = tk.Frame(self.parent, bg="#f4f4f4")
        container.pack(pady=10)

        tk.Label(container, text="Registro de Sedes",
                 font=("Arial", 14, "bold"),
                 bg="#f4f4f4",
                 fg="#1e8449").grid(row=0, columnspan=2, pady=10)

        self.entries = {
            "cod": self.crear_campo(container, "Código Único:", 1),
            "nom": self.crear_campo(container, "Nombre Comercial:", 2),
            "con": self.crear_campo(container, "Concepto Culinario:", 3),
            "dir": self.crear_campo(container, "Dirección:", 4),
            "tel": self.crear_campo(container, "Teléfono:", 5),
            "cap": self.crear_campo(container, "Capacidad:", 6),
            "ger": self.crear_campo(container, "Gerente:", 7)
        }

        self.crear_botones(self.parent, self.save, self.clear)

    def save(self):
        messagebox.showinfo("Éxito", "Restaurante registrado")

    def clear(self):
        for e in self.entries.values():
            e.delete(0, tk.END)