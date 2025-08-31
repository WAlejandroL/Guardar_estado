import tkinter as tk
from tkinter import messagebox
import json
import os

SAVE_FILE = "formulario.json"

def cargar_estado():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return json.load(f)
    return {"nombre": "", "correo": "", "edad": "", "comentarios": ""}

def guardar_estado(event=None):
    estado = {
        "nombre": entry_nombre.get(),
        "correo": entry_correo.get(),
        "edad": entry_edad.get(),
        "comentarios": text_comentarios.get("1.0", tk.END).strip()
    }
    with open(SAVE_FILE, "w") as f:
        json.dump(estado, f, indent=4)

def enviar_formulario():
    if os.path.exists(SAVE_FILE):
        os.remove(SAVE_FILE)  # 🔹 Borrar el estado al enviar
    messagebox.showinfo("Enviado", "Formulario enviado con éxito")
    # Limpiar campos
    entry_nombre.delete(0, tk.END)
    entry_correo.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    text_comentarios.delete("1.0", tk.END)

# --- GUI ---
root = tk.Tk()
root.title("Formulario con Guardado Automático")

# Cargar estado previo
estado = cargar_estado()

# Nombre
tk.Label(root, text="Nombre:").grid(row=0, column=0, sticky="w")
entry_nombre = tk.Entry(root, width=30)
entry_nombre.insert(0, estado["nombre"])
entry_nombre.grid(row=0, column=1)
entry_nombre.bind("<FocusOut>", guardar_estado)  # 🔹 Guarda al salir del campo

# Correo
tk.Label(root, text="Correo:").grid(row=1, column=0, sticky="w")
entry_correo = tk.Entry(root, width=30)
entry_correo.insert(0, estado["correo"])
entry_correo.grid(row=1, column=1)
entry_correo.bind("<FocusOut>", guardar_estado)

# Edad
tk.Label(root, text="Edad:").grid(row=2, column=0, sticky="w")
entry_edad = tk.Entry(root, width=30)
entry_edad.insert(0, estado["edad"])
entry_edad.grid(row=2, column=1)
entry_edad.bind("<FocusOut>", guardar_estado)

# Comentarios
tk.Label(root, text="Comentarios:").grid(row=3, column=0, sticky="nw")
text_comentarios = tk.Text(root, width=30, height=5)
text_comentarios.insert("1.0", estado["comentarios"])
text_comentarios.grid(row=3, column=1)
text_comentarios.bind("<FocusOut>", guardar_estado)

# Botón enviar
btn_guardar = tk.Button(root, text="Enviar", command=enviar_formulario)
btn_guardar.grid(row=4, column=0, columnspan=2, pady=10)

root.mainloop()
# 🔹 Guarda el estado al cerrar la ventana