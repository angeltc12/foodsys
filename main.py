import tkinter as tk
from tkinter import ttk, messagebox

from modulos.restaurantes import RestaurantesModule
from modulos.empleados import EmpleadosModule
from modulos.menu import MenuModule
from modulos.inventario import InventarioModule


class FoodSysApp(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("FoodSys")
        self.geometry("1000x700")
        self.configure(bg="#f4f4f4")

        header = tk.Label(
            self,
            text="SABORES GOURMET - DASHBOARD",
            font=("Helvetica", 18, "bold"),
            bg="#2c3e50",
            fg="white",
            pady=10
        )
        header.pack(fill="x")

        notebook = ttk.Notebook(self)
        notebook.pack(expand=True, fill="both", padx=10, pady=10)

        tab1 = ttk.Frame(notebook)
        tab2 = ttk.Frame(notebook)
        tab3 = ttk.Frame(notebook)
        tab4 = ttk.Frame(notebook)

        notebook.add(tab1, text="Restaurantes")
        notebook.add(tab2, text="Empleados")
        notebook.add(tab3, text="Menú")
        notebook.add(tab4, text="Inventario")

        RestaurantesModule(tab1, self.crear_campo, self.crear_botones)
        EmpleadosModule(tab2, self.crear_campo, self.crear_botones)
        MenuModule(tab3, self.crear_campo, self.crear_botones)
        InventarioModule(tab4, self.crear_campo, self.crear_botones)

    def crear_campo(self, parent, text, row):

        tk.Label(
            parent,
            text=text,
            font=("Arial", 10, "bold"),
            bg="#f4f4f4"
        ).grid(row=row, column=0, padx=10, pady=5, sticky="w")

        entry = tk.Entry(parent, width=35, relief="solid", bd=1)
        entry.grid(row=row, column=1, padx=10, pady=5)

        return entry

    def crear_botones(self, parent, save, clear):

        frame = tk.Frame(parent, bg="#f4f4f4")
        frame.pack(pady=20)

        tk.Button(
            frame,
            text="Guardar",
            command=save,
            bg="#27ae60",
            fg="white",
            activebackground="#1e8449",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=12
        ).pack(side="left", padx=6)

        tk.Button(
            frame,
            text="Actualizar",
            command=lambda: messagebox.showinfo("Actualizar", "Registro actualizado correctamente"),
            bg="#2980b9",
            fg="white",
            activebackground="#1f618d",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=12
        ).pack(side="left", padx=6)

        tk.Button(
            frame,
            text="Eliminar",
            command=lambda: messagebox.showwarning("Eliminar", "Registro eliminado"),
            bg="#c0392b",
            fg="white",
            activebackground="#922b21",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=12
        ).pack(side="left", padx=6)

        tk.Button(
            frame,
            text="Limpiar",
            command=clear,
            bg="#f39c12",
            fg="white",
            activebackground="#d68910",
            font=("Arial", 10, "bold"),
            relief="flat",
            cursor="hand2",
            width=12
        ).pack(side="left", padx=6)


if __name__ == "__main__":
    app = FoodSysApp()
    app.mainloop()