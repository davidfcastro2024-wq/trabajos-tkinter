from tkinter import *

root = Tk()
root.title("Marcos con Grid")

# Marco 1
marco_principal1 = Frame(root, width=100, height=100, bg="red")
marco_principal1.grid(row=0, column=0)

# Marco 2
marco_principal2 = Frame(root, width=100, height=100, bg="blue")
marco_principal2.grid(row=0, column=1)

# Marco 3
marco_principal3 = Frame(root, width=100, height=100, bg="yellow")
marco_principal3.grid(row=1, column=0)

# Marco 4
marco_principal4 = Frame(root, width=100, height=100, bg="green")
marco_principal4.grid(row=1, column=1)

# Marco 5
marco_principal5 = Frame(root, width=100, height=100, bg="orange")
marco_principal5.grid(row=2, column=0)

# Marco 6
marco_principal6 = Frame(root, width=100, height=100, bg="black")
marco_principal6.grid(row=2, column=1)

# Botón
boton1 = Button(root, text="No presiones el botón",
                bg="red", padx=100, pady=25,
                state=DISABLED)
boton1.grid(row=1, column=2)

root.mainloop()