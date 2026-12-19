# areas.py
# =====================================================================
# PUNTO 6 DEL PROYECTO
#
# Calcular el area de cada figura presente en una lista de puntos,
# guardar cada figura como un dato (identificador, tipo, area y puntos)
# y ordenar las figuras de menor a mayor area.
#
# Pasos del punto 6:
#   1. Obtener todas las figuras de la lista (usando figuras.py).
#   2. Calcular el área de cada una (fórmula del topógrafo).
#   3. Guardar cada figura como un "registro" con id, tipo, área y puntos.
#   4. Ordenar los registros por área con merge sort.
#
# El ordenamiento es un merge sort escrito a mano (sin sorted ni .sort()).
# =====================================================================

# Traemos de figuras.py las funciones que devuelven las figuras con sus
# vértices (las del punto 5)
from figuras import (listar_rectangulos, listar_cuadrados,
                     listar_triangulos_acutangulos,
                     listar_triangulos_rectangulos)


# ---------------------------------------------------------------
# Area
# ---------------------------------------------------------------

def area_poligono(puntos):
    """Area por la formula del topografo (shoelace). Funciona para los
    triangulos y para los rectangulos/cuadrados con vertices en orden.
    Con coordenadas enteras la suma es entera y el area es un entero o
    un entero mas 0.5 (exacto en decimal). Costo: O(v) = O(1)."""
    # v = cantidad de vértices (3 o 4)
    v = len(puntos)
    suma = 0
    # Para cada vértice i y el siguiente j (el último se une con el primero):
    #   suma += x_i * y_j - x_j * y_i
    # Es la fórmula del topógrafo; solo usa multiplicaciones y restas
    # de enteros.
    for i in range(0, v):
        j = (i + 1) % v
        suma = suma + puntos[i][0] * puntos[j][1] - puntos[j][0] * puntos[i][1]
    # Según el sentido en que se recorran los vértices la suma puede salir
    # negativa; el área siempre es positiva, así que se toma el valor absoluto
    if suma < 0:
        suma = -suma
    # El área es la mitad de la suma
    return suma / 2


# ---------------------------------------------------------------
# Registros: una figura = un dato con identificador, tipo, area y puntos
# ---------------------------------------------------------------

def crear_registros(lista):
    """Retorna un registro por cada figura de la lista de puntos.
    Identificadores: R1, R2... (rectangulos), C1... (cuadrados),
    TA1... (triangulos acutangulos), TR1... (triangulos rectangulos).
    Costo: el de listar las figuras, O(n^4), mas O(f) para las areas."""
    # registros guardará un diccionario por cada figura encontrada
    registros = []
    # Cuatro grupos: (prefijo del identificador, figuras de ese tipo)
    grupos = [("R", listar_rectangulos(lista)),
              ("C", listar_cuadrados(lista)),
              ("TA", listar_triangulos_acutangulos(lista)),
              ("TR", listar_triangulos_rectangulos(lista))]
    for prefijo, figuras in grupos:
        # El contador numera las figuras de cada tipo: R1, R2, R3...
        contador = 0
        for figura in figuras:
            contador = contador + 1
            # Cada figura se guarda como un dato con 4 campos
            registros.append({
                "id": prefijo + str(contador),
                "tipo": figura["tipo"],
                "area": area_poligono(figura["puntos"]),
                "puntos": figura["puntos"],
            })
    return registros


# ---------------------------------------------------------------
# Ordenamiento: merge sort por area (estable: a igual area conserva
# el orden en que se generaron las figuras)
#
# Merge sort = dividir el arreglo en dos mitades, ordenar cada mitad
# (llamándose a sí mismo) y MEZCLAR las dos mitades ya ordenadas.
# ---------------------------------------------------------------

def mezclar(a, izq, medio, der):
    """Mezcla a[izq..medio] y a[medio+1..der], ya ordenados. Costo: O(m)
    con m = der - izq + 1."""
    # Copiamos cada mitad a una lista aparte para no pisar los datos
    # mientras mezclamos
    izquierda = []
    for x in range(izq, medio + 1):
        izquierda.append(a[x])
    derecha = []
    for x in range(medio + 1, der + 1):
        derecha.append(a[x])
    # i recorre la mitad izquierda, j la derecha y k la posición de "a"
    # donde se escribe el siguiente elemento
    i = 0
    j = 0
    k = izq
    # Mientras queden elementos en ambas mitades, pasamos el de MENOR área
    while i < len(izquierda) and j < len(derecha):
        # Se usa <= (y no <) para que ante un empate salga primero el de
        # la izquierda: así el ordenamiento es ESTABLE
        if izquierda[i]["area"] <= derecha[j]["area"]:
            a[k] = izquierda[i]
            i = i + 1
        else:
            a[k] = derecha[j]
            j = j + 1
        k = k + 1
    # Si sobraron elementos en la izquierda, se copian tal cual al final
    while i < len(izquierda):
        a[k] = izquierda[i]
        i = i + 1
        k = k + 1
    # Si sobraron elementos en la derecha, se copian tal cual al final
    while j < len(derecha):
        a[k] = derecha[j]
        j = j + 1
        k = k + 1


def ordenar_mezcla(a, izq, der):
    """Ordena a[izq..der] por area. T(m) = 2T(m/2) + O(m) = O(m log m)."""
    # Caso base: con 0 o 1 elemento (izq >= der) ya está ordenado
    if izq < der:
        # Punto medio del tramo (división entera)
        medio = (izq + der) // 2
        # Ordena la mitad izquierda
        ordenar_mezcla(a, izq, medio)
        # Ordena la mitad derecha
        ordenar_mezcla(a, medio + 1, der)
        # Mezcla las dos mitades ya ordenadas
        mezclar(a, izq, medio, der)


def ordenar_por_area(registros):
    """Ordena los registros de menor a mayor area (en el mismo arreglo)."""
    # Se ordena todo el arreglo: desde la posición 0 hasta la última
    ordenar_mezcla(registros, 0, len(registros) - 1)
    return registros


# ---------------------------------------------------------------
# Presentacion
# Funciones que convierten los datos en texto para mostrarlos.
# ---------------------------------------------------------------

def formatear_area(area):
    # Si el área es un número entero (6.0) se muestra sin decimales ("6");
    # si tiene medio (38.5) se muestra tal cual
    entero = int(area)
    if area == entero:
        return str(entero)
    return str(area)


def formatear_puntos(puntos):
    # Convierte la lista de puntos en un texto como "(1,1) (5,1) (1,-2)"
    texto = ""
    for p in puntos:
        # Separa cada punto con un espacio (menos el primero)
        if texto != "":
            texto = texto + " "
        texto = texto + "(" + str(p[0]) + "," + str(p[1]) + ")"
    return texto


def formatear_registro(r):
    # Una línea con el formato: id | tipo | area = ... | puntos
    return (r["id"] + " | " + r["tipo"] + " | area = " +
            formatear_area(r["area"]) + " | " + formatear_puntos(r["puntos"]))


def figuras_ordenadas_por_area(lista):
    """Todo el punto 6 junto: crea los registros y los ordena."""
    # Esta es la función que llama main.py: primero crea los registros
    # (con áreas) y luego los ordena de menor a mayor área
    return ordenar_por_area(crear_registros(lista))


# ---------------------------------------------------------------
# Prueba rapida
# Solo se ejecuta si corres este archivo directamente (py areas.py).
# ---------------------------------------------------------------
if __name__ == "__main__":
    from puntos import LISTAS_DE_PUNTOS

    numero = 1
    # Para cada lista de prueba imprime sus figuras ordenadas por área
    for lista in LISTAS_DE_PUNTOS:
        registros = figuras_ordenadas_por_area(lista)
        print("Lista", numero, "->", len(registros), "figuras")
        for r in registros:
            print("  ", formatear_registro(r))
        numero = numero + 1
