import tkinter as tk
from tkinter import ttk, messagebox

ventana = tk.Tk()
ventana.title("Cuestionario")
ventana.geometry("700x750")

respuestas = {}

# PREGUNTAS CON RADIOBUTTON 


tk.Label(ventana, text="1. ¿Capital de Francia?").pack()
r1 = tk.StringVar()
tk.Radiobutton(ventana, text="Madrid", variable=r1, value="Madrid").pack()
tk.Radiobutton(ventana, text="París", variable=r1, value="París").pack()
tk.Radiobutton(ventana, text="Roma", variable=r1, value="Roma").pack()
respuestas["p1"] = (r1, "París")

tk.Label(ventana, text="2. ¿Resultado de 5 x 3?").pack()
r2 = tk.StringVar()
tk.Radiobutton(ventana, text="15", variable=r2, value="15").pack()
tk.Radiobutton(ventana, text="10", variable=r2, value="10").pack()
tk.Radiobutton(ventana, text="20", variable=r2, value="20").pack()
respuestas["p2"] = (r2, "15")

tk.Label(ventana, text="3. ¿Color del cielo despejado?").pack()
r3 = tk.StringVar()
tk.Radiobutton(ventana, text="Azul", variable=r3, value="Azul").pack()
tk.Radiobutton(ventana, text="Rojo", variable=r3, value="Rojo").pack()
tk.Radiobutton(ventana, text="Verde", variable=r3, value="Verde").pack()
respuestas["p3"] = (r3, "Azul")

# PREGUNTAS CON SELECT 

tk.Label(ventana, text="4. ¿Lenguaje usado con Tkinter?").pack()
combo1 = ttk.Combobox(ventana, values=["Java", "Python", "C++"])
combo1.pack()
respuestas["p4"] = (combo1, "Python")

tk.Label(ventana, text="5. ¿Planeta rojo?").pack()
combo2 = ttk.Combobox(ventana, values=["Venus", "Marte", "Júpiter"])
combo2.pack()
respuestas["p5"] = (combo2, "Marte")

# PREGUNTAS CON CHECKBUTTON 


tk.Label(ventana, text="6. Selecciona los números pares").pack()
c1 = tk.IntVar()
c2 = tk.IntVar()
c3 = tk.IntVar()
tk.Checkbutton(ventana, text="2", variable=c1).pack()
tk.Checkbutton(ventana, text="3", variable=c2).pack()
tk.Checkbutton(ventana, text="4", variable=c3).pack()
respuestas["p6"] = ((c1, c2, c3), (1, 0, 1))  # 2 y 4 correctos

tk.Label(ventana, text="7. Selecciona lenguajes de programación").pack()
c4 = tk.IntVar()
c5 = tk.IntVar()
c6 = tk.IntVar()
tk.Checkbutton(ventana, text="Python", variable=c4).pack()
tk.Checkbutton(ventana, text="HTML", variable=c5).pack()
tk.Checkbutton(ventana, text="C++", variable=c6).pack()
respuestas["p7"] = ((c4, c5, c6), (1, 0, 1))  # Python y C++


# PREGUNTAS CON SPINBOX 


tk.Label(ventana, text="8. ¿Cuánto es 7 + 3?").pack()
spin1 = tk.Spinbox(ventana, from_=0, to=20)
spin1.pack()
respuestas["p8"] = (spin1, "10")

tk.Label(ventana, text="9. ¿Cuántos días tiene una semana?").pack()
spin2 = tk.Spinbox(ventana, from_=1, to=10)
spin2.pack()
respuestas["p9"] = (spin2, "7")

tk.Label(ventana, text="10. ¿Cuántos continentes hay?").pack()
spin3 = tk.Spinbox(ventana, from_=1, to=10)
spin3.pack()
respuestas["p10"] = (spin3, "7")

# FUNCIÓN EVALUAR


def evaluar():
    correctas = 0
    incorrectas = 0

    for clave, valor in respuestas.items():

        # Checkbutton
        if clave in ["p6", "p7"]:
            vars_check, correctos = valor
            seleccion = tuple(v.get() for v in vars_check)
            if seleccion == correctos:
                correctas += 1
            else:
                incorrectas += 1

        # Combobox
        elif clave in ["p4", "p5"]:
            widget, correcta = valor
            if widget.get() == correcta:
                correctas += 1
            else:
                incorrectas += 1

        # Spinbox
        elif clave in ["p8", "p9", "p10"]:
            widget, correcta = valor
            if widget.get() == correcta:
                correctas += 1
            else:
                incorrectas += 1

        # Radiobutton
        else:
            var, correcta = valor
            if var.get() == correcta:
                correctas += 1
            else:
                incorrectas += 1

    estado = "Aprueba ✅" if correctas >= 6 else "No aprueba ❌"

    messagebox.showinfo(
        "Resultado Final",
        f"Respuestas correctas: {correctas}\n"
        f"Respuestas incorrectas: {incorrectas}\n"
        f"Estado: {estado}"
    )

# Botón para  evaluar
tk.Button(ventana, text="Evaluar", command=evaluar, bg="green", fg="white").pack(pady=20)

ventana.mainloop()