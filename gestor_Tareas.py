"""
Nombre: Nathalia Teresa Barreiro Castro
Asignatura: Programación Orientado a Objetos "E"
Descripción:
Esta aplicación es una interfaz gráfica desarrollada con Tkinter que permite
gestionar una lista de tareas, el usuario puede añadir nuevas tareas,
marcarlas como completadas y eliminarlas, la aplicación responde a eventos
como clics de botones, pulsación de la tecla Enter y doble clic en una tarea.
"""
import tkinter as tk
from tkinter import messagebox


class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        # Lista interna de tareas (texto, estado)
        self.tasks = []

        # Campo de entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)
        self.entry.bind("<Return>", self.add_task_event)

        # Lista de tareas
        self.listbox = tk.Listbox(root, width=50, height=10)
        self.listbox.pack(pady=10)

        # Botones
        btn_frame = tk.Frame(root)
        btn_frame.pack()

        self.add_btn = tk.Button(btn_frame, text="Añadir Tarea", command=self.add_task)
        self.add_btn.grid(row=0, column=0, padx=5)

        self.complete_btn = tk.Button(btn_frame, text="Marcar como Completada", command=self.complete_task)
        self.complete_btn.grid(row=0, column=1, padx=5)

        self.delete_btn = tk.Button(btn_frame, text="Eliminar Tarea", command=self.delete_task)
        self.delete_btn.grid(row=0, column=2, padx=5)

        # Evento opcional: doble clic para completar
        self.listbox.bind("<Double-Button-1>", self.complete_task_event)

    # Añadir tarea (botón)
    def add_task(self):
        task_text = self.entry.get().strip()
        if task_text == "":
            messagebox.showwarning("Advertencia", "No puedes añadir una tarea vacía")
            return

        self.tasks.append({"text": task_text, "completed": False})
        self.update_listbox()
        self.entry.delete(0, tk.END)

    # Añadir tarea con Enter
    def add_task_event(self, event):
        self.add_task()

    # Marcar como completada
    def complete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        index = selected[0]
        self.tasks[index]["completed"] = True
        self.update_listbox()

    # Evento doble clic
    def complete_task_event(self, event):
        self.complete_task()

    # Eliminar tarea
    def delete_task(self):
        selected = self.listbox.curselection()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona una tarea")
            return

        index = selected[0]
        del self.tasks[index]
        self.update_listbox()

    # Actualizar lista visual
    def update_listbox(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            if task["completed"]:
                self.listbox.insert(tk.END, "✔ " + task["text"])
            else:
                self.listbox.insert(tk.END, task["text"])


# Ejecutar aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()