# main.py
# =====================================================================
# PROGRAMA PRINCIPAL (el que se ejecuta con: py main.py)
#
# Une todos los demás archivos:
#   - menu para escoger la lista de puntos y el conjunto de figuras (punto 5)
#   - dibujo del plano, los puntos y las figuras escogidas (puntos 4 y 5)
#   - listado de las figuras de la lista con identificador, area y puntos,
#     ordenado de menor a mayor area (punto 6)
#
# Idea: main.py casi no calcula nada; usa las funciones de los otros
# archivos "como piezas" y solo se encarga de la ventana y el menú.
# =====================================================================

# Librería de ventanas (solo para el menú y el dibujo)
import tkinter as tk

# Datos: las 5 listas de puntos (punto 1)
from puntos import LISTAS_DE_PUNTOS
# Lógica: funciones que devuelven las figuras de cada tipo (punto 5)
from figuras import (listar_rectangulos, listar_cuadrados,
                     listar_triangulos_acutangulos,
                     listar_triangulos_rectangulos)
# Dibujo: tamaño de la ventana y funciones para dibujar (puntos 4 y 5)
from dibujo import TAM, dibujar_plano_y_puntos, dibujar_figuras
# Áreas: figuras ordenadas por área y su formato de texto (punto 6)
from areas import figuras_ordenadas_por_area, formatear_registro

# Opciones del menu de figuras (el indice es el valor de la opcion)
# Es decir: 0 = Solo puntos, 1 = Rectángulos, 2 = Cuadrados,
# 3 = Triángulos acutángulos, 4 = Triángulos rectángulos, 5 = Todas.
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
    # Empezamos con una lista vacía y le vamos agregando los tipos pedidos
    figuras = []
    # Opción 1 (Rectángulos) u opción 5 (Todas): agrega los rectángulos
    if opcion == 1 or opcion == 5:
        figuras = figuras + listar_rectangulos(lista)
    # Opción 2 (Cuadrados) u opción 5: agrega los cuadrados
    if opcion == 2 or opcion == 5:
        figuras = figuras + listar_cuadrados(lista)
    # Opción 3 (T. acutángulos) u opción 5: agrega los acutángulos
    if opcion == 3 or opcion == 5:
        figuras = figuras + listar_triangulos_acutangulos(lista)
    # Opción 4 (T. rectángulos) u opción 5: agrega los triángulos rectángulos
    if opcion == 4 or opcion == 5:
        figuras = figuras + listar_triangulos_rectangulos(lista)
    # Con la opción 0 (Solo puntos) no se cumple ningún "if" y queda vacía
    return figuras


def dibujar_seleccion(canvas, lista, opcion):
    """Dibuja el plano, los puntos y las figuras de la opcion escogida.
    Retorna la cantidad de figuras dibujadas."""
    # 1. Dibuja el plano y los puntos; devuelve la escala usada
    escala = dibujar_plano_y_puntos(canvas, lista)
    # 2. Obtiene las figuras que pidió el usuario
    figuras = obtener_figuras(lista, opcion)
    # 3. Las dibuja encima, con la misma escala del plano
    dibujar_figuras(canvas, figuras, escala)
    # Devuelve cuántas figuras se dibujaron (para mostrarlo en el menú)
    return len(figuras)


def mostrar_areas(raiz, lista, numero):
    """Abre una ventana con todas las figuras de la lista (identificador,
    tipo, area y puntos), ordenadas de menor a mayor area."""
    # Punto 6: figuras con su área, ya ordenadas de menor a mayor
    registros = figuras_ordenadas_por_area(lista)
    # Toplevel = una ventana nueva encima de la ventana principal
    ventana = tk.Toplevel(raiz)
    ventana.title("Lista " + str(numero) + ": figuras ordenadas por área")
    # Cuadro de texto donde se escribe el listado, con barra de desplazamiento
    texto = tk.Text(ventana, width=90, height=20, font=("Courier", 10))
    barra = tk.Scrollbar(ventana, command=texto.yview)
    texto.config(yscrollcommand=barra.set)
    barra.pack(side="right", fill="y")
    texto.pack(side="left", fill="both", expand=True)
    # Primera línea: cuántas figuras hay en la lista
    texto.insert("end", "Lista " + str(numero) + ": " + str(len(registros)) +
                 " figuras, de menor a mayor área\n\n")
    # Si la lista no tiene ninguna figura (como la Lista 5) se avisa
    if len(registros) == 0:
        texto.insert("end", "No se puede formar ninguna figura.\n")
    # Una línea por figura: id | tipo | area | puntos
    for r in registros:
        texto.insert("end", formatear_registro(r) + "\n")
    # Se bloquea el cuadro para que el usuario no pueda escribir en él
    texto.config(state="disabled")


def iniciar():
    # Ventana principal
    raiz = tk.Tk()
    raiz.title("Plano cartesiano y figuras")

    # panel = columna izquierda con el menú; canvas = lienzo derecho
    # donde se dibuja el plano
    panel = tk.Frame(raiz)
    panel.pack(side="left", fill="y", padx=10, pady=10)
    canvas = tk.Canvas(raiz, width=TAM, height=TAM, bg="white")
    canvas.pack(side="right")

    # Variables que "recuerdan" qué opción está seleccionada en el menú:
    #   var_lista  -> índice de la lista (0 = Lista 1, 1 = Lista 2, ...)
    #   var_opcion -> opción de figuras (5 = "Todas las figuras" al inicio)
    var_lista = tk.IntVar(value=0)
    var_opcion = tk.IntVar(value=5)
    # Texto informativo: cantidad de puntos y de figuras dibujadas
    etiqueta_info = tk.Label(panel, text="", justify="left")

    def redibujar():
        # Se llama cada vez que el usuario cambia una opción del menú
        # Lista de puntos seleccionada
        lista = LISTAS_DE_PUNTOS[var_lista.get()]
        # Dibuja plano, puntos y figuras según la opción escogida
        cantidad = dibujar_seleccion(canvas, lista, var_opcion.get())
        # Actualiza el texto con la cantidad de puntos y de figuras
        etiqueta_info.config(text="Puntos: " + str(len(lista)) +
                             "\nFiguras dibujadas: " + str(cantidad))

    # ---- Menú 1: botones de selección para la lista de puntos ----
    tk.Label(panel, text="Lista de puntos", font=("Arial", 10, "bold")).pack(
        anchor="w")
    # Un botón por cada lista de LISTAS_DE_PUNTOS (por eso, si agregas una
    # lista nueva, el botón aparece solo)
    for i in range(0, len(LISTAS_DE_PUNTOS)):
        tk.Radiobutton(panel, text="Lista " + str(i + 1), variable=var_lista,
                       value=i, command=redibujar).pack(anchor="w")

    # ---- Menú 2: botones de selección para las figuras a proyectar ----
    tk.Label(panel, text="\nFiguras a proyectar",
             font=("Arial", 10, "bold")).pack(anchor="w")
    # Un botón por cada texto de OPCIONES; su valor es su posición (0 a 5)
    for i in range(0, len(OPCIONES)):
        tk.Radiobutton(panel, text=OPCIONES[i], variable=var_opcion,
                       value=i, command=redibujar).pack(anchor="w")

    # ---- Botón del punto 6: abre la ventana con las áreas ordenadas ----
    tk.Label(panel, text="").pack()
    tk.Button(panel, text="Ver áreas ordenadas",
              command=lambda: mostrar_areas(
                  raiz, LISTAS_DE_PUNTOS[var_lista.get()],
                  var_lista.get() + 1)).pack(anchor="w")
    tk.Label(panel, text="").pack()
    etiqueta_info.pack(anchor="w")

    # Dibuja por primera vez (Lista 1 con todas las figuras)
    redibujar()
    # mainloop mantiene la ventana abierta y atenta a los clics
    raiz.mainloop()


# Solo arranca el programa si ejecutas este archivo directamente
if __name__ == "__main__":
    iniciar()
