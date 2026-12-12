# main.py
# Programa principal. Por ahora cubre los puntos 4 y 5:
#   - menu para escoger la lista de puntos y el conjunto de figuras
#   - dibujo del plano, los puntos y las figuras escogidas
# (el punto 6 se agregara aqui: areas, identificadores y ordenamiento)

import tkinter as tk

from puntos import LISTAS_DE_PUNTOS
from figuras import (listar_rectangulos, listar_cuadrados,
                     listar_triangulos_acutangulos,
                     listar_triangulos_rectangulos)
from dibujo import TAM, dibujar_plano_y_puntos, dibujar_figuras

# Opciones del menu de figuras (el indice es el valor de la opcion)
OPCIONES = [
    "Solo puntos",
    "Rectángulos",
    "Cuadrados",
    "Triángulos acutángulos",
    "Triángulos rectángulos",
    "Todas las figuras",
]


def obtener_figuras(lista, opcion):
    """Retorna las figuras de la lista que corresponden a la opcion.
    Costo: O(n^4) si la opcion incluye rectangulos o cuadrados,
    O(n^3) si solo incluye triangulos."""
    figuras = []
    if opcion == 1 or opcion == 5:
        figuras = figuras + listar_rectangulos(lista)
    if opcion == 2 or opcion == 5:
        figuras = figuras + listar_cuadrados(lista)
    if opcion == 3 or opcion == 5:
        figuras = figuras + listar_triangulos_acutangulos(lista)
    if opcion == 4 or opcion == 5:
        figuras = figuras + listar_triangulos_rectangulos(lista)
    return figuras


def dibujar_seleccion(canvas, lista, opcion):
    """Dibuja el plano, los puntos y las figuras de la opcion escogida.
    Retorna la cantidad de figuras dibujadas."""
    escala = dibujar_plano_y_puntos(canvas, lista)
    figuras = obtener_figuras(lista, opcion)
    dibujar_figuras(canvas, figuras, escala)
    return len(figuras)


def iniciar():
    raiz = tk.Tk()
    raiz.title("Plano cartesiano y figuras")

    panel = tk.Frame(raiz)
    panel.pack(side="left", fill="y", padx=10, pady=10)
    canvas = tk.Canvas(raiz, width=TAM, height=TAM, bg="white")
    canvas.pack(side="right")

    var_lista = tk.IntVar(value=0)
    var_opcion = tk.IntVar(value=5)
    etiqueta_info = tk.Label(panel, text="", justify="left")

    def redibujar():
        lista = LISTAS_DE_PUNTOS[var_lista.get()]
        cantidad = dibujar_seleccion(canvas, lista, var_opcion.get())
        etiqueta_info.config(text="Puntos: " + str(len(lista)) +
                             "\nFiguras dibujadas: " + str(cantidad))

    tk.Label(panel, text="Lista de puntos", font=("Arial", 10, "bold")).pack(
        anchor="w")
    for i in range(0, len(LISTAS_DE_PUNTOS)):
        tk.Radiobutton(panel, text="Lista " + str(i + 1), variable=var_lista,
                       value=i, command=redibujar).pack(anchor="w")

    tk.Label(panel, text="\nFiguras a proyectar",
             font=("Arial", 10, "bold")).pack(anchor="w")
    for i in range(0, len(OPCIONES)):
        tk.Radiobutton(panel, text=OPCIONES[i], variable=var_opcion,
                       value=i, command=redibujar).pack(anchor="w")

    tk.Label(panel, text="").pack()
    etiqueta_info.pack(anchor="w")

    redibujar()
    raiz.mainloop()


if __name__ == "__main__":
    iniciar()
