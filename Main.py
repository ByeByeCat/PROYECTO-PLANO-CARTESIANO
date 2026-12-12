# main.py
# Programa principal:
#   - menu para escoger la lista de puntos y el conjunto de figuras (punto 5)
#   - dibujo del plano, los puntos y las figuras escogidas (puntos 4 y 5)
#   - listado de las figuras de la lista con identificador, area y puntos,
#     ordenado de menor a mayor area (punto 6)

import tkinter as tk

from puntos import LISTAS_DE_PUNTOS
from figuras import (listar_rectangulos, listar_cuadrados,
                     listar_triangulos_acutangulos,
                     listar_triangulos_rectangulos)
from dibujo import TAM, dibujar_plano_y_puntos, dibujar_figuras
from areas import figuras_ordenadas_por_area, formatear_registro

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


def mostrar_areas(raiz, lista, numero):
    """Abre una ventana con todas las figuras de la lista (identificador,
    tipo, area y puntos), ordenadas de menor a mayor area."""
    registros = figuras_ordenadas_por_area(lista)
    ventana = tk.Toplevel(raiz)
    ventana.title("Lista " + str(numero) + ": figuras ordenadas por área")
    texto = tk.Text(ventana, width=90, height=20, font=("Courier", 10))
    barra = tk.Scrollbar(ventana, command=texto.yview)
    texto.config(yscrollcommand=barra.set)
    barra.pack(side="right", fill="y")
    texto.pack(side="left", fill="both", expand=True)
    texto.insert("end", "Lista " + str(numero) + ": " + str(len(registros)) +
                 " figuras, de menor a mayor área\n\n")
    if len(registros) == 0:
        texto.insert("end", "No se puede formar ninguna figura.\n")
    for r in registros:
        texto.insert("end", formatear_registro(r) + "\n")
    texto.config(state="disabled")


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
    tk.Button(panel, text="Ver áreas ordenadas",
              command=lambda: mostrar_areas(
                  raiz, LISTAS_DE_PUNTOS[var_lista.get()],
                  var_lista.get() + 1)).pack(anchor="w")
    tk.Label(panel, text="").pack()
    etiqueta_info.pack(anchor="w")

    redibujar()
    raiz.mainloop()


if __name__ == "__main__":
    iniciar()
