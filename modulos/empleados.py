import tkinter as tk
from tkinter import messagebox

class EmpleadosModule:

    def __init__(self, parent, crear_campo, crear_botones):
        self.parent = parent
        self.crear_campo = crear_campo
        self.crear_botones = crear_botones
        self.init_ui()

    def init_ui(self):
        container = tk.Frame(self.parent, bg="#f4f4f4")
        container.pack(pady=10)

        tk.Label(container, text="Gestión de Empleados",
                 font=("Arial", 14, "bold"),
                 bg="#f4f4f4",
                 fg="#1e8449").grid(row=0, columnspan=2, pady=10)

        self.entries = {
            "id": self.crear_campo(container, "Documento:", 1),
            "nom": self.crear_campo(container, "Nombre:", 2),
            "car": self.crear_campo(container, "Cargo:", 3),
            "sed": self.crear_campo(container, "Restaurante:", 4),
            "sal": self.crear_campo(container, "Salario:", 5),
            "fec": self.crear_campo(container, "Fecha Contrato:", 6)
        }

        self.crear_botones(self.parent, self.save, self.clear)

    def save(self):
        messagebox.showinfo("Empleado", "Empleado registrado")

    def clear(self):
        for e in self.entries.values():
            e.delete(0, tk.END)