from tkinter import *
from tkinter.messagebox import *
root = Tk()
root.title("Este es el título de la ventana principal")

def muestra_ventana():
    respuesta = askquestion(title="Pregunta seria", message="¿Debería dejar el programa y salir a la calle?.")
    if respuesta == "no":
        showinfo(title="¡A seguir programando!", message="Estupendo, eligió la respuesta correcta.")
    if respuesta == "yes":
        respuesta_retry = askretrycancel(title="Botón equivocado", message="Haga click en 'Reintentar' para seguir programando.")
        if respuesta_retry:
            showinfo(title="¡A seguir programando!", message="Estupendo, eligió la respuesta correcta.")
        else:
            showinfo(title="¡Adiós...", message="Qué tengas un buen día T.T.")

boton1 = Button(root, text="Enviar", command=muestra_ventana, width=75).pack()

root.mainloop()