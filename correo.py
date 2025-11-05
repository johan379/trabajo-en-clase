import re
import tkinter as tk
from tkinter import messagebox

def validar():
    e = entrada.get().strip()
    if re.search(r'.+@.+\..+', e):
        messagebox.showinfo("Resultado", f"Correo válido: {e}\nUsuario: {e.split('@')[0]}")
    else:
        messagebox.showerror("Error", "Correo inválido")

v = tk.Tk()
v.title("Validador de Correos")
tk.Label(v, text="Ingresa un correo:").pack(pady=5)
entrada = tk.Entry(v, width=35)
entrada.pack(pady=5)
tk.Button(v, text="Validar", command=validar, bg="#4CAF50", fg="white").pack(pady=10)
v.mainloop()
