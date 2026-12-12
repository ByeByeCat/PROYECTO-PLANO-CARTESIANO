# dibujo.py
# Punto 4 del proyecto: dibujar un plano cartesiano y pintar cada uno de
# los puntos de una lista (como la Figura 1 del enunciado).
#
# tkinter solo se usa para trazar (lineas, circulos y texto). Los calculos
# (limite, paso de las marcas, conversion a pixeles) se hacen a mano.

import tkinter as tk

TAM = 700            # la ventana es de TAM x TAM pixeles
CENTRO = TAM // 2    # pixel donde queda el origen (0,0)
MARGEN = 50          # espacio libre entre el borde y el ultimo valor
MAX_MARCAS = 30      # maximo de marcas por semieje
ROJO = "red"


# ---------------------------------------------------------------
# Algoritmos de calculo
# ---------------------------------------------------------------

def valor_absoluto(v):
    if v < 0:
        return -v
    return v


def calcular_limite(lista):
    """Mayor |coordenada| de la lista, mas 1 (asi ningun punto queda en
    el borde y el limite nunca es 0). Costo: O(n)."""
    mayor = 0
    for p in lista:
        ax = valor_absoluto(p[0])
        ay = valor_absoluto(p[1])
        if ax > mayor:
            mayor = ax
        if ay > mayor:
            mayor = ay
    return mayor + 1


def calcular_paso(limite):
    """Cada cuantas unidades va una marca en los ejes, de modo que haya
    a lo sumo MAX_MARCAS marcas por semieje. Costo: O(log limite)."""
    paso = 1
    while limite // paso > MAX_MARCAS:
        paso = paso * 2
    return paso


def calcular_escala(limite):
    """Pixeles por unidad: el semieje util mide TAM/2 - MARGEN pixeles."""
    return (CENTRO - MARGEN) / limite


def a_pixel(x, y, escala):
    """Convierte un punto del plano a pixeles de la pantalla (el eje y de
    la pantalla crece hacia abajo, por eso se resta). Costo: O(1)."""
    return (CENTRO + x * escala, CENTRO - y * escala)


# ---------------------------------------------------------------
# Algoritmos de dibujo
# ---------------------------------------------------------------

def dibujar_plano(canvas, limite, paso, escala):
    """Traza los dos ejes y sus marcas. Costo: O(limite / paso), que es
    a lo sumo 2 * MAX_MARCAS + 1 marcas por eje, es decir O(1)."""
    extremo = limite * escala
    canvas.create_line(CENTRO - extremo, CENTRO, CENTRO + extremo, CENTRO,
                       fill=ROJO)
    canvas.create_line(CENTRO, CENTRO - extremo, CENTRO, CENTRO + extremo,
                       fill=ROJO)
    k = limite // paso
    t = -k * paso
    while t <= k * paso:
        px = CENTRO + t * escala
        py = CENTRO - t * escala
        canvas.create_line(px, CENTRO - 3, px, CENTRO + 3, fill=ROJO)
        canvas.create_line(CENTRO - 3, py, CENTRO + 3, py, fill=ROJO)
        t = t + paso


def dibujar_puntos(canvas, lista, escala):
    """Pinta cada punto con su etiqueta (x,y). Costo: O(n)."""
    for p in lista:
        px, py = a_pixel(p[0], p[1], escala)
        canvas.create_oval(px - 2, py - 2, px + 2, py + 2,
                           fill=ROJO, outline=ROJO)
        etiqueta = "(" + str(p[0]) + "," + str(p[1]) + ")"
        canvas.create_text(px + 5, py - 7, text=etiqueta, fill=ROJO,
                           anchor="w", font=("Arial", 8))


def dibujar_plano_y_puntos(canvas, lista):
    """Limpia el canvas y dibuja el plano con todos los puntos de la lista.
    Devuelve la escala usada, para que otros dibujos (figuras, punto 5)
    puedan convertir coordenadas con a_pixel. Costo total: O(n)."""
    canvas.delete("all")
    limite = calcular_limite(lista)
    paso = calcular_paso(limite)
    escala = calcular_escala(limite)
    dibujar_plano(canvas, limite, paso, escala)
    dibujar_puntos(canvas, lista, escala)
    return escala


# Color de las lineas de cada tipo de figura (los puntos siguen en rojo)
COLORES = {
    "Rectángulo": "blue",
    "Cuadrado": "green",
    "Triángulo acutángulo": "orange",
    "Triángulo rectángulo": "purple",
}


def dibujar_figura(canvas, puntos, escala, color):
    """Une con lineas los vertices consecutivos y cierra la figura
    (ultimo vertice con el primero). Costo: O(v), con v = 3 o 4 -> O(1)."""
    v = len(puntos)
    for i in range(0, v):
        x1, y1 = a_pixel(puntos[i][0], puntos[i][1], escala)
        j = (i + 1) % v
        x2, y2 = a_pixel(puntos[j][0], puntos[j][1], escala)
        canvas.create_line(x1, y1, x2, y2, fill=color, width=2)


def dibujar_figuras(canvas, figuras, escala):
    """Dibuja todas las figuras de la lista. Costo: O(f), con f figuras."""
    for figura in figuras:
        dibujar_figura(canvas, figura["puntos"], escala,
                       COLORES[figura["tipo"]])


def mostrar_puntos(lista, titulo="Puntos"):
    """Abre una ventana con el plano y los puntos de la lista."""
    ventana = tk.Tk()
    ventana.title(titulo)
    canvas = tk.Canvas(ventana, width=TAM, height=TAM, bg="white")
    canvas.pack()
    dibujar_plano_y_puntos(canvas, lista)
    ventana.mainloop()


# ---------------------------------------------------------------
# Prueba rapida
# ---------------------------------------------------------------
if __name__ == "__main__":
    from puntos import LISTAS_DE_PUNTOS

    print("Listas disponibles: 1 a", len(LISTAS_DE_PUNTOS))
    opcion = int(input("Numero de la lista a dibujar: "))
    mostrar_puntos(LISTAS_DE_PUNTOS[opcion - 1], "Lista " + str(opcion))
