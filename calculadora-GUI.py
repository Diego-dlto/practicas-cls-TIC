import tkinter as tk
from tkinter import messagebox
import math

def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1+num2
    messagebox.showinfo("Suma", f"Resultado: {res}")
def restar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1-num2
    messagebox.showinfo("Resta", f"Resultado: {res}")

def multi():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1*num2
    messagebox.showinfo("Multiplicar", f"Resultado: {res}")

def divid():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1/num2
    messagebox.showinfo("Dividir", f"Resultado: {res}")

def raiz():
    num1=float(caja_num1.get())
    res=math.sqrt(num1)
    messagebox.showinfo("Raiz cuadrada", f"Resultado: {res}")

def potencia():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=math.pow(num1, num2)
    messagebox.showinfo("Raiz cuadrada", f"Resultado: {res}")

#crear ventana
ventana=tk.Tk()
ventana.title("CALCULADORA")
etiqueta=tk.Label(ventana, text="Numero 1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta=tk.Label(ventana, text="Numero 2")
etiqueta.grid(row=0, column=1, padx=5, pady=2)

#crear entradas de texto
caja_num1=tk.Entry(ventana, width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)

caja_num2=tk.Entry(ventana, width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)

#crear un boton
boton_sumar=tk.Button(ventana, text="Sumar", width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5, pady=5)

boton_restar=tk.Button(ventana, text="Restar", width=10, command=restar)
boton_restar.grid(row=2, column=1, padx=5, pady=5)

boton_multi=tk.Button(ventana, text="Multi", width=10, command=multi)
boton_multi.grid(row=3, column=0, padx=5, pady=5)

boton_divid=tk.Button(ventana, text="Dividir", width=10, command=divid)
boton_divid.grid(row=3, column=1, padx=5, pady=5)

boton_raiz=tk.Button(ventana, text="Raiz cuadrada", width=10, command=raiz)
boton_raiz.grid(row=4, column=0, padx=5, pady=5)

boton_potencia=tk.Button(ventana, text="Potencia", width=10, command=potencia)
boton_potencia.grid(row=4, column=1, padx=5, pady=5)

#iniciar la interfaz grafica
ventana.mainloop()