from tkinter import *
root = Tk()

# Marco1
marco_principal1= Frame()
marco_principal1.grid(row=0, column=0)
marco_principal1.config(width="100", height="100")
marco_principal1.config(bg="red")

# Marco2
marco_principal2= Frame()
marco_principal2.grid(row=1, column=0)
marco_principal2.config(width="100", height="100")
marco_principal2.config(bg="blue")

# Marco3
marco_principal3= Frame()
marco_principal3.grid(row=1, column=1)
marco_principal3.config(width="100", height="100")
marco_principal3.config(bg="yellow")

# Marco4
marco_principal4= Frame()
marco_principal4.grid(row=2, column=0)
marco_principal4.config(width=100, height="100")
marco_principal4.config(bg="green")

# Marco5
marco_principal5= Frame()
marco_principal5.grid(row=2, column=1)
marco_principal5.config(width=100, height="100")
marco_principal5.config(bg="orange")

root.mainloop()