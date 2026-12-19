# puntos.py
# =====================================================================
# PUNTO 1 DEL PROYECTO: listas de puntos para proyectar en el plano
# cartesiano.
#
# Este archivo NO tiene algoritmos: solo guarda los datos de prueba que
# usan todos los demás archivos (figuras.py, dibujo.py, areas.py, main.py).
# =====================================================================
#
# Convenciones:
#   - Cada punto es una tupla (x, y) con coordenadas enteras.
#       Ejemplo: (3, -2) es el punto con x = 3 y y = -2.
#       Se usan enteros para no tener errores de decimales al comparar
#       ángulos y distancias.
#   - Cada lista tiene mínimo 4 puntos y no repite puntos.
#       (El enunciado pide mínimo 4 puntos por lista.)
#   - Hay mínimo 4 listas de prueba (aquí son 5).
#       (El enunciado pide mínimo 4 listas.)

# Lista 1: los puntos de la Figura 2 del enunciado.
# Con estos puntos se forman 1 rectángulo, 1 triángulo acutángulo
# y 6 triángulos rectángulos.
LISTA_1 = [(1, 1), (1, 5), (5, 1), (1, -2), (5, -2)]

# Lista 2: los puntos de la Figura 1 del enunciado (9 puntos, incluye
# coordenadas grandes y negativas para probar el dibujo del plano).
# Los paréntesis dejan la lista partida en dos renglones, pero sigue
# siendo UNA sola lista de 9 puntos.
LISTA_2 = [(3, 20), (14, 9), (4, 5), (3, 2), (15, 2),
           (-4, -5), (7, -5), (24, -5), (7, -24)]

# Lista 3: contiene un cuadrado de lado 4 y un punto aislado.
# Sirve para probar el cuadrado (que también cuenta como rectángulo).
LISTA_3 = [(-3, -3), (1, -3), (1, 1), (-3, 1), (6, 5)]

# Lista 4: contiene un triangulo acutangulo claro: (0,0), (4,0), (2,3).
LISTA_4 = [(0, 0), (4, 0), (2, 3), (-2, -5)]

# Lista 5: puntos colineales; no se puede formar ninguna figura.
# Están todos sobre la misma recta (y = x), por eso no hay triángulos
# ni rectángulos: es el caso de "lista sin figuras".
LISTA_5 = [(0, 0), (1, 1), (2, 2), (3, 3)]

# Conjunto de todas las listas, para que el menu del programa principal
# pueda escoger cual proyectar.
# main.py recorre esta lista para crear los botones "Lista 1", "Lista 2"...
# Si agregas una LISTA_6, solo debes añadirla aquí y el menú la mostrará.
LISTAS_DE_PUNTOS = [LISTA_1, LISTA_2, LISTA_3, LISTA_4, LISTA_5]
