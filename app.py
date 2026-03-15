import random
import string
import tkinter as tk
from tkinter import messagebox

historial = []

# ---------------------------
# Generar contraseña
# ---------------------------
def generar_password():

    letras = list(string.ascii_uppercase)
    digitos = list(string.digits)
    simbolos = ['!', '@', '#', '$', '%']

    parte_letras = random.sample(letras, 3)
    parte_digitos = random.sample(digitos, 3)
    parte_simbolos = random.sample(simbolos, 2)

    password = ''.join(parte_letras + parte_digitos + parte_simbolos)

    resultado_password.config(text=password)

    historial.append(password)
    actualizar_historial()


# ---------------------------
# Copiar contraseña
# ---------------------------
def copiar_password():

    password = resultado_password.cget("text")

    if password == "--------":
        messagebox.showwarning("Aviso", "Primero genera una contraseña")
        return

    ventana.clipboard_clear()
    ventana.clipboard_append(password)

    messagebox.showinfo("Copiado", "Contraseña copiada al portapapeles")


# ---------------------------
# Mostrar historial
# ---------------------------
def actualizar_historial():

    lista_historial.delete(0, tk.END)

    for p in historial:
        lista_historial.insert(tk.END, p)


# ---------------------------
# Calcular regla del producto
# ---------------------------
def calcular_regla():

    letras = 26 * 25 * 24
    digitos = 10 * 9 * 8
    simbolos = 5 * 4

    total = letras * digitos * simbolos

    explicacion = f"""
Regla del Producto

Letras:
26 × 25 × 24

Dígitos:
10 × 9 × 8

Símbolos:
5 × 4

TOTAL:
{total} contraseñas posibles
"""

    messagebox.showinfo("Cálculo Matemático", explicacion)


# ---------------------------
# Ventana principal
# ---------------------------
ventana = tk.Tk()
ventana.title("Sistema de Seguridad - Generador de Contraseñas")
ventana.geometry("600x500")
ventana.configure(bg="#1e272e")


# ---------------------------
# Titulo
# ---------------------------
titulo = tk.Label(
    ventana,
    text="Generador de Contraseñas",
    font=("Arial",18,"bold"),
    bg="#1e272e",
    fg="white"
)

titulo.pack(pady=20)


# ---------------------------
# Resultado contraseña
# ---------------------------
resultado_password = tk.Label(
    ventana,
    text="--------",
    font=("Consolas",22,"bold"),
    bg="#1e272e",
    fg="#00ffcc"
)

resultado_password.pack(pady=10)


# ---------------------------
# Botones
# ---------------------------
frame_botones = tk.Frame(ventana, bg="#1e272e")
frame_botones.pack(pady=10)

boton_generar = tk.Button(
    frame_botones,
    text="Generar contraseña",
    font=("Arial",12),
    width=18,
    command=generar_password
)

boton_generar.grid(row=0, column=0, padx=10)


boton_copiar = tk.Button(
    frame_botones,
    text="Copiar",
    font=("Arial",12),
    width=12,
    command=copiar_password
)

boton_copiar.grid(row=0, column=1, padx=10)


boton_regla = tk.Button(
    ventana,
    text="Ver cálculo (Regla del Producto)",
    font=("Arial",12),
    command=calcular_regla
)

boton_regla.pack(pady=10)


# ---------------------------
# Historial
# ---------------------------
label_historial = tk.Label(
    ventana,
    text="Historial de contraseñas generadas",
    font=("Arial",12,"bold"),
    bg="#1e272e",
    fg="white"
)

label_historial.pack(pady=10)


lista_historial = tk.Listbox(
    ventana,
    width=30,
    height=8,
    font=("Consolas",12)
)

lista_historial.pack()


ventana.mainloop()

import tkinter as tk

ventana = tk.Tk()
ventana.title("Prueba de ventana")
ventana.geometry("400x200")

label = tk.Label(ventana, text="Python GUI funcionando", font=("Arial", 16))
label.pack(pady=50)

ventana.mainloop()