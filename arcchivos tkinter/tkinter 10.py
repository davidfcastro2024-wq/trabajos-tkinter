from tkinter import *
from tkinter.messagebox import *
root = Tk()
root.title("Este es el título de la ventana principal")

def muestra_ventana():
    showinfo(title="Aquí va el título del cuadro de diálogo", message="Este es el mensaje que se muestra al usuario.")

boton1 = Button(root, text="Enviar", command=muestra_ventana, width=75).pack()

root.mainloop()