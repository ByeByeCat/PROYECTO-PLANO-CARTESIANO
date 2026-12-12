# areas.py
# Punto 6 del proyecto: calcular el area de cada figura presente en una
# lista de puntos, guardar cada figura como un dato (identificador, tipo,
# area y puntos) y ordenar las figuras de menor a mayor area.
#
# El ordenamiento es un merge sort escrito a mano (sin sorted ni .sort()).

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
    v = len(puntos)
    suma = 0
    for i in range(0, v):
        j = (i + 1) % v
        suma = suma + puntos[i][0] * puntos[j][1] - puntos[j][0] * puntos[i][1]
    if suma < 0:
        suma = -suma
    return suma / 2


# ---------------------------------------------------------------
# Registros: una figura = un dato con identificador, tipo, area y puntos
# ---------------------------------------------------------------

def crear_registros(lista):
    """Retorna un registro por cada figura de la lista de puntos.
    Identificadores: R1, R2... (rectangulos), C1... (cuadrados),
    TA1... (triangulos acutangulos), TR1... (triangulos rectangulos).
    Costo: el de listar las figuras, O(n^4), mas O(f) para las areas."""
    registros = []
    grupos = [("R", listar_rectangulos(lista)),
              ("C", listar_cuadrados(lista)),
              ("TA", listar_triangulos_acutangulos(lista)),
              ("TR", listar_triangulos_rectangulos(lista))]
    for prefijo, figuras in grupos:
        contador = 0
        for figura in figuras:
            contador = contador + 1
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
# ---------------------------------------------------------------

def mezclar(a, izq, medio, der):
    """Mezcla a[izq..medio] y a[medio+1..der], ya ordenados. Costo: O(m)
    con m = der - izq + 1."""
    izquierda = []
    for x in range(izq, medio + 1):
        izquierda.append(a[x])
    derecha = []
    for x in range(medio + 1, der + 1):
        derecha.append(a[x])
    i = 0
    j = 0
    k = izq
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i]["area"] <= derecha[j]["area"]:
            a[k] = izquierda[i]
            i = i + 1
        else:
            a[k] = derecha[j]
            j = j + 1
        k = k + 1
    while i < len(izquierda):
        a[k] = izquierda[i]
        i = i + 1
        k = k + 1
    while j < len(derecha):
        a[k] = derecha[j]
        j = j + 1
        k = k + 1


def ordenar_mezcla(a, izq, der):
    """Ordena a[izq..der] por area. T(m) = 2T(m/2) + O(m) = O(m log m)."""
    if izq < der:
        medio = (izq + der) // 2
        ordenar_mezcla(a, izq, medio)
        ordenar_mezcla(a, medio + 1, der)
        mezclar(a, izq, medio, der)


def ordenar_por_area(registros):
    """Ordena los registros de menor a mayor area (en el mismo arreglo)."""
    ordenar_mezcla(registros, 0, len(registros) - 1)
    return registros


# ---------------------------------------------------------------
# Presentacion
# ---------------------------------------------------------------

def formatear_area(area):
    entero = int(area)
    if area == entero:
        return str(entero)
    return str(area)


def formatear_puntos(puntos):
    texto = ""
    for p in puntos:
        if texto != "":
            texto = texto + " "
        texto = texto + "(" + str(p[0]) + "," + str(p[1]) + ")"
    return texto


def formatear_registro(r):
    return (r["id"] + " | " + r["tipo"] + " | area = " +
            formatear_area(r["area"]) + " | " + formatear_puntos(r["puntos"]))


def figuras_ordenadas_por_area(lista):
    """Todo el punto 6 junto: crea los registros y los ordena."""
    return ordenar_por_area(crear_registros(lista))


# ---------------------------------------------------------------
# Prueba rapida
# ---------------------------------------------------------------
if __name__ == "__main__":
    from puntos import LISTAS_DE_PUNTOS

    numero = 1
    for lista in LISTAS_DE_PUNTOS:
        registros = figuras_ordenadas_por_area(lista)
        print("Lista", numero, "->", len(registros), "figuras")
        for r in registros:
            print("  ", formatear_registro(r))
        numero = numero + 1
