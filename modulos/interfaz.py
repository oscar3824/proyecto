from tkinter import Tk, Label, Frame

def saludar(saludo):
    app = Tk()
    ventana = Frame(app, width=250, height=100)
    app.title("Saludar")
    etiqueta= Label(app, text = saludo)

    etiqueta.pack()
    ventana.pack()
    app.mainloop()

saludar("Buenas tardes")