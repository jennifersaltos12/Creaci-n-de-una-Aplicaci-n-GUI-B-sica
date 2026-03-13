#JENNIFER SALTOS TAREA S13

import tkinter as tk

# FUNCIONES La lógica del programa

def agregar_dato():
    texto = campo_entrada.get()  # Captura lo que escribiste
    if texto != "":              # Si no está vacío
        lista_visual.insert(tk.END, texto)  # Lo añade a la lista
        campo_entrada.delete(0, tk.END)     # Borra el campo para escribir de nuevo

def limpiar_datos():
    lista_visual.delete(0, tk.END)  # Borra todo el contenido de la lista

# INTERFAZ GRÁFICA El diseño

# 1. Crear la ventana principal
ventana = tk.Tk()
ventana.title("Mi Aplicación de Datos - Tarea TICs")
ventana.geometry("350x400")

# 2.Etiqueta
instruccion = tk.Label(ventana, text="Escribe algo para agregar:")
instruccion.pack(pady=10)

# 3.Campo de texto
campo_entrada = tk.Entry(ventana)
campo_entrada.pack(pady=5)

# 4.Botón Agregar
boton_agregar = tk.Button(ventana, text="Agregar", command=agregar_dato)
boton_agregar.pack(pady=5)

# 5.Lista para mostrar datos--Listbox
lista_visual = tk.Listbox(ventana)
lista_visual.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

# 6.Botón "Limpiar" ---Evento
boton_limpiar = tk.Button(ventana, text="Limpiar Lista", command=limpiar_datos)
boton_limpiar.pack(pady=10)

# --- INICIAR LA APLICACIÓN ---
ventana.mainloop()