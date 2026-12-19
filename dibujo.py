# dibujo.py
# =====================================================================
# PUNTOS 4 Y 5 DEL PROYECTO (parte gráfica)
#
#   Punto 4: dibujar un plano cartesiano y pintar cada uno de los
#            puntos de una lista (como la Figura 1 del enunciado).
#   Punto 5: dibujar las figuras encontradas sobre ese plano
#            (como la Figura 2 del enunciado).
#
# tkinter solo se usa para trazar (lineas, circulos y texto). Los calculos
# (limite, paso de las marcas, conversion a pixeles) se hacen a mano.
# =====================================================================

# tkinter es la librería de ventanas de Python; la llamamos "tk" para
# escribir menos. Aquí solo se usa para DIBUJAR.
import tkinter as tk

# ---- Constantes de la ventana (puedes cambiarlas y todo se ajusta) ----
TAM = 700            # la ventana es de TAM x TAM pixeles
CENTRO = TAM // 2    # pixel donde queda el origen (0,0)
MARGEN = 50          # espacio libre entre el borde y el ultimo valor
MAX_MARCAS = 30      # maximo de marcas por semieje
ROJO = "red"         # color de los ejes, las marcas y los puntos


# ---------------------------------------------------------------
# Algoritmos de calculo
# Aquí NO se dibuja nada: solo se calculan números.
# ---------------------------------------------------------------

def valor_absoluto(v):
    # Si el número es negativo, le cambiamos el signo; si no, queda igual.
    # (Se escribe a mano en vez de usar abs().)
    if v < 0:
        return -v
    return v


def calcular_limite(lista):
    """Mayor |coordenada| de la lista, mas 1 (asi ningun punto queda en
    el borde y el limite nunca es 0). Costo: O(n)."""
    # mayor guarda el valor absoluto más grande visto hasta ahora
    mayor = 0
    # Recorremos todos los puntos de la lista (n puntos: costo O(n))
    for p in lista:
        # p[0] es la x del punto y p[1] es la y
        ax = valor_absoluto(p[0])
        ay = valor_absoluto(p[1])
        # Si la x o la y de este punto supera al mayor, lo actualizamos
        if ax > mayor:
            mayor = ax
        if ay > mayor:
            mayor = ay
    # El +1 deja un espacio libre al borde del plano
    return mayor + 1


def calcular_paso(limite):
    """Cada cuantas unidades va una marca en los ejes, de modo que haya
    a lo sumo MAX_MARCAS marcas por semieje. Costo: O(log limite)."""
    # Empezamos con una marca por unidad
    paso = 1
    # Mientras haya más de 30 marcas en un lado, duplicamos el paso
    # (así si las coordenadas son muy grandes, el plano no se llena
    # de marcas). "//" es la división entera.
    while limite // paso > MAX_MARCAS:
        paso = paso * 2
    return paso


def calcular_escala(limite):
    """Pixeles por unidad: el semieje util mide TAM/2 - MARGEN pixeles."""
    # Desde el centro hasta el borde hay CENTRO píxeles; le quitamos el
    # margen y lo repartimos entre las "limite" unidades que caben.
    return (CENTRO - MARGEN) / limite


def a_pixel(x, y, escala):
    """Convierte un punto del plano a pixeles de la pantalla (el eje y de
    la pantalla crece hacia abajo, por eso se resta). Costo: O(1)."""
    # px = centro + x * escala  -> hacia la derecha si x es positivo
    # py = centro - y * escala  -> en la pantalla "arriba" es un número
    #                              menor, por eso se resta la y
    return (CENTRO + x * escala, CENTRO - y * escala)


# ---------------------------------------------------------------
# Algoritmos de dibujo
# Aquí sí se usa tkinter. "canvas" es el lienzo donde se pinta.
# ---------------------------------------------------------------

def dibujar_plano(canvas, limite, paso, escala):
    """Traza los dos ejes y sus marcas. Costo: O(limite / paso), que es
    a lo sumo 2 * MAX_MARCAS + 1 marcas por eje, es decir O(1)."""
    # extremo = cuántos píxeles mide cada semieje desde el centro
    extremo = limite * escala
    # Eje x: línea horizontal de izquierda a derecha, pasando por el centro
    canvas.create_line(CENTRO - extremo, CENTRO, CENTRO + extremo, CENTRO,
                       fill=ROJO)
    # Eje y: línea vertical de arriba a abajo, pasando por el centro
    canvas.create_line(CENTRO, CENTRO - extremo, CENTRO, CENTRO + extremo,
                       fill=ROJO)
    # k = cuántas marcas caben a cada lado del origen
    k = limite // paso
    # t es la posición de la marca (en unidades del plano); empieza en el
    # extremo negativo y avanza de "paso" en "paso" hasta el extremo positivo
    t = -k * paso
    while t <= k * paso:
        # Posición en píxeles de la marca t sobre cada eje
        px = CENTRO + t * escala
        py = CENTRO - t * escala
        # Marca vertical pequeña sobre el eje x (3 píxeles arriba y abajo)
        canvas.create_line(px, CENTRO - 3, px, CENTRO + 3, fill=ROJO)
        # Marca horizontal pequeña sobre el eje y
        canvas.create_line(CENTRO - 3, py, CENTRO + 3, py, fill=ROJO)
        t = t + paso


def dibujar_puntos(canvas, lista, escala):
    """Pinta cada punto con su etiqueta (x,y). Costo: O(n)."""
    for p in lista:
        # Convertimos el punto del plano a píxeles de la pantalla
        px, py = a_pixel(p[0], p[1], escala)
        # Círculo pequeño (de 4 píxeles) centrado en el punto
        canvas.create_oval(px - 2, py - 2, px + 2, py + 2,
                           fill=ROJO, outline=ROJO)
        # Texto con las coordenadas, por ejemplo "(3,20)"
        etiqueta = "(" + str(p[0]) + "," + str(p[1]) + ")"
        # Se escribe un poco a la derecha y arriba del punto
        canvas.create_text(px + 5, py - 7, text=etiqueta, fill=ROJO,
                           anchor="w", font=("Arial", 8))


def dibujar_plano_y_puntos(canvas, lista):
    """Limpia el canvas y dibuja el plano con todos los puntos de la lista.
    Devuelve la escala usada, para que otros dibujos (figuras, punto 5)
    puedan convertir coordenadas con a_pixel. Costo total: O(n)."""
    # Borra todo lo que hubiera dibujado antes
    canvas.delete("all")
    # Paso 1: cuánto debe medir el plano para que quepan todos los puntos
    limite = calcular_limite(lista)
    # Paso 2: cada cuántas unidades va una marca
    paso = calcular_paso(limite)
    # Paso 3: cuántos píxeles mide cada unidad
    escala = calcular_escala(limite)
    # Paso 4: dibujar ejes con marcas y luego los puntos
    dibujar_plano(canvas, limite, paso, escala)
    dibujar_puntos(canvas, lista, escala)
    # Se devuelve la escala para dibujar las figuras con la misma medida
    return escala


# Color de las lineas de cada tipo de figura (los puntos siguen en rojo)
# El diccionario relaciona el nombre del tipo (el mismo que guarda
# figuras.py en cada figura) con el color de sus líneas.
COLORES = {
    "Rectángulo": "blue",
    "Cuadrado": "green",
    "Triángulo acutángulo": "orange",
    "Triángulo rectángulo": "purple",
}


def dibujar_figura(canvas, puntos, escala, color):
    """Une con lineas los vertices consecutivos y cierra la figura
    (ultimo vertice con el primero). Costo: O(v), con v = 3 o 4 -> O(1)."""
    # v = cantidad de vértices (3 si es triángulo, 4 si es rectángulo/cuadrado)
    v = len(puntos)
    for i in range(0, v):
        # Vértice actual, convertido a píxeles
        x1, y1 = a_pixel(puntos[i][0], puntos[i][1], escala)
        # Vértice siguiente; el "% v" hace que después del último vuelva
        # al primero y así la figura queda cerrada
        j = (i + 1) % v
        x2, y2 = a_pixel(puntos[j][0], puntos[j][1], escala)
        # Línea entre los dos vértices, con el color del tipo y más gruesa
        canvas.create_line(x1, y1, x2, y2, fill=color, width=2)


def dibujar_figuras(canvas, figuras, escala):
    """Dibuja todas las figuras de la lista. Costo: O(f), con f figuras."""
    # Para cada figura busca el color de su tipo en COLORES y la dibuja
    for figura in figuras:
        dibujar_figura(canvas, figura["puntos"], escala,
                       COLORES[figura["tipo"]])


def mostrar_puntos(lista, titulo="Puntos"):
    """Abre una ventana con el plano y los puntos de la lista."""
    # Esta función es para probar solo el punto 4 (sin menú)
    ventana = tk.Tk()
    ventana.title(titulo)
    canvas = tk.Canvas(ventana, width=TAM, height=TAM, bg="white")
    canvas.pack()
    dibujar_plano_y_puntos(canvas, lista)
    # mainloop mantiene la ventana abierta hasta que el usuario la cierre
    ventana.mainloop()


# ---------------------------------------------------------------
# Prueba rapida
# Solo se ejecuta si corres este archivo directamente (py dibujo.py).
# ---------------------------------------------------------------
if __name__ == "__main__":
    from puntos import LISTAS_DE_PUNTOS

    print("Listas disponibles: 1 a", len(LISTAS_DE_PUNTOS))
    # Pide por consola el número de la lista y la dibuja
    opcion = int(input("Numero de la lista a dibujar: "))
    mostrar_puntos(LISTAS_DE_PUNTOS[opcion - 1], "Lista " + str(opcion))
    print("Listas disponibles: 1 a", len(LISTAS_DE_PUNTOS))
    opcion = int(input("Numero de la lista a dibujar: "))
    mostrar_puntos(LISTAS_DE_PUNTOS[opcion - 1], "Lista " + str(opcion))
