import math
import tkinter as tk
from tkinter import messagebox


class Notas:
    def __init__(self, lista_notas):
        if len(lista_notas) != 5:
            raise ValueError("Deben ingresarse exactamente cinco notas.")
        self.lista_notas = lista_notas

    def calcular_promedio(self):
        return sum(self.lista_notas) / len(self.lista_notas)

    def calcular_desviacion(self):
        promedio = self.calcular_promedio()
        suma = sum((nota - promedio) ** 2 for nota in self.lista_notas)
        return math.sqrt(suma / len(self.lista_notas))

    def calcular_mayor(self):
        return max(self.lista_notas)

    def calcular_menor(self):
        return min(self.lista_notas)


class VentanaNotas:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Notas")
        self.ventana.geometry("330x360")
        self.ventana.resizable(False, False)

        self.campos = []
        self.promedio = tk.StringVar(value="Promedio = ")
        self.desviacion = tk.StringVar(value="Desviacion estandar = ")
        self.mayor = tk.StringVar(value="Nota mayor = ")
        self.menor = tk.StringVar(value="Nota menor = ")

        self.crear_componentes()

    def crear_componentes(self):
        for i in range(5):
            etiqueta = tk.Label(self.ventana, text=f"Nota {i + 1}:")
            etiqueta.place(x=30, y=25 + i * 35, width=90, height=25)

            campo = tk.Entry(self.ventana)
            campo.place(x=130, y=25 + i * 35, width=150, height=25)
            self.campos.append(campo)

        boton_calcular = tk.Button(self.ventana, text="Calcular", command=self.calcular)
        boton_calcular.place(x=45, y=205, width=110, height=30)

        boton_limpiar = tk.Button(self.ventana, text="Limpiar", command=self.limpiar)
        boton_limpiar.place(x=175, y=205, width=110, height=30)

        tk.Label(self.ventana, textvariable=self.promedio, anchor="w").place(x=30, y=255, width=270, height=22)
        tk.Label(self.ventana, textvariable=self.desviacion, anchor="w").place(x=30, y=280, width=270, height=22)
        tk.Label(self.ventana, textvariable=self.mayor, anchor="w").place(x=30, y=305, width=270, height=22)
        tk.Label(self.ventana, textvariable=self.menor, anchor="w").place(x=30, y=330, width=270, height=22)

    def calcular(self):
        valores = []
        try:
            for campo in self.campos:
                texto = campo.get().strip()
                if texto == "":
                    messagebox.showwarning("Dato faltante", "Debe ingresar las cinco notas.")
                    return
                valores.append(float(texto))

            notas = Notas(valores)
            self.promedio.set(f"Promedio = {notas.calcular_promedio():.2f}")
            self.desviacion.set(f"Desviacion estandar = {notas.calcular_desviacion():.2f}")
            self.mayor.set(f"Nota mayor = {notas.calcular_mayor():.2f}")
            self.menor.set(f"Nota menor = {notas.calcular_menor():.2f}")
        except ValueError:
            messagebox.showerror("Error de formato", "Ingrese solo datos numericos.")

    def limpiar(self):
        for campo in self.campos:
            campo.delete(0, tk.END)
        self.promedio.set("Promedio = ")
        self.desviacion.set("Desviacion estandar = ")
        self.mayor.set("Nota mayor = ")
        self.menor.set("Nota menor = ")

    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    VentanaNotas().ejecutar()
