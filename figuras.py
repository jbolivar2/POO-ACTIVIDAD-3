import math
import tkinter as tk
from tkinter import messagebox


class FiguraGeometrica:
    def calcular_volumen(self):
        raise NotImplementedError

    def calcular_superficie(self):
        raise NotImplementedError


class Cilindro(FiguraGeometrica):
    def __init__(self, radio, altura):
        self.radio = radio
        self.altura = altura

    def calcular_volumen(self):
        return math.pi * self.altura * self.radio ** 2

    def calcular_superficie(self):
        area_lateral = 2 * math.pi * self.radio * self.altura
        area_bases = 2 * math.pi * self.radio ** 2
        return area_lateral + area_bases


class Esfera(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def calcular_volumen(self):
        return (4 / 3) * math.pi * self.radio ** 3

    def calcular_superficie(self):
        return 4 * math.pi * self.radio ** 2


class Piramide(FiguraGeometrica):
    def __init__(self, base, altura, apotema):
        self.base = base
        self.altura = altura
        self.apotema = apotema

    def calcular_volumen(self):
        return (self.base ** 2 * self.altura) / 3

    def calcular_superficie(self):
        area_base = self.base ** 2
        area_lateral = 2 * self.base * self.apotema
        return area_base + area_lateral


class VentanaFigura:
    def __init__(self, titulo, campos, crear_figura):
        self.ventana = tk.Toplevel()
        self.ventana.title(titulo)
        self.ventana.geometry("340x250")
        self.ventana.resizable(False, False)
        self.crear_figura = crear_figura
        self.entradas = {}
        self.volumen = tk.StringVar(value="Volumen (cm3): ")
        self.superficie = tk.StringVar(value="Superficie (cm2): ")

        self.crear_componentes(campos)

    def crear_componentes(self, campos):
        for i, campo in enumerate(campos):
            tk.Label(self.ventana, text=f"{campo.capitalize()} (cm):").place(x=30, y=25 + i * 35, width=110, height=25)
            entrada = tk.Entry(self.ventana)
            entrada.place(x=150, y=25 + i * 35, width=140, height=25)
            self.entradas[campo] = entrada

        y_boton = 35 + len(campos) * 35
        tk.Button(self.ventana, text="Calcular", command=self.calcular).place(x=150, y=y_boton, width=140, height=30)
        tk.Label(self.ventana, textvariable=self.volumen, anchor="w").place(x=30, y=y_boton + 50, width=280, height=25)
        tk.Label(self.ventana, textvariable=self.superficie, anchor="w").place(x=30, y=y_boton + 80, width=280, height=25)

    def calcular(self):
        try:
            valores = {}
            for nombre, entrada in self.entradas.items():
                texto = entrada.get().strip()
                if texto == "":
                    messagebox.showwarning("Dato faltante", f"Debe ingresar el valor de {nombre}.")
                    return
                valores[nombre] = float(texto)

            figura = self.crear_figura(valores)
            self.volumen.set(f"Volumen (cm3): {figura.calcular_volumen():.2f}")
            self.superficie.set(f"Superficie (cm2): {figura.calcular_superficie():.2f}")
        except ValueError:
            messagebox.showerror("Error de formato", "Ingrese solo datos numericos.")


class VentanaPrincipal:
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Figuras geometricas")
        self.ventana.geometry("380x150")
        self.ventana.resizable(False, False)
        self.crear_componentes()

    def crear_componentes(self):
        tk.Button(self.ventana, text="Cilindro", command=self.abrir_cilindro).place(x=30, y=55, width=100, height=30)
        tk.Button(self.ventana, text="Esfera", command=self.abrir_esfera).place(x=140, y=55, width=100, height=30)
        tk.Button(self.ventana, text="Piramide", command=self.abrir_piramide).place(x=250, y=55, width=100, height=30)

    def abrir_cilindro(self):
        VentanaFigura("Cilindro", ["radio", "altura"], lambda valores: Cilindro(valores["radio"], valores["altura"]))

    def abrir_esfera(self):
        VentanaFigura("Esfera", ["radio"], lambda valores: Esfera(valores["radio"]))

    def abrir_piramide(self):
        VentanaFigura(
            "Piramide",
            ["base", "altura", "apotema"],
            lambda valores: Piramide(valores["base"], valores["altura"], valores["apotema"]),
        )

    def ejecutar(self):
        self.ventana.mainloop()


if __name__ == "__main__":
    VentanaPrincipal().ejecutar()
