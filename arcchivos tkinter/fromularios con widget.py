from tkinter import *

root = Tk()
root.title("Inicio de Sesión")

# Texto inicial
texto1 = Label(root, text="Introduzca su nombre de usuario y contraseña.")
texto1.grid(row=0, column=0)

# Entrada usuario
entrada1 = Entry(root, width=25)
entrada1.grid(row=1, column=0)

# Entrada contraseña
entrada2 = Entry(root, width=25, show="*")
entrada2.grid(row=2, column=0)

# Función del botón
def click_boton():
    texto = Label(root, text=f"Hola '{entrada1.get()}', inició sesión correctamente.")
    texto.grid(row=4, column=0)

# Botón
boton1 = Button(root, text="Enviar", bg="red",
                padx=100, pady=15,
                command=click_boton)
boton1.grid(row=3, column=0)

root.mainloop()