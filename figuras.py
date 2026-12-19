# figuras.py
# =====================================================================
# PUNTOS 2, 3 Y 5 (parte lógica) DEL PROYECTO
#
#   Punto 2: ¿se puede formar cada figura con los puntos de la lista?
#            (rectángulo, cuadrado, triángulo acutángulo y rectángulo)
#   Punto 3: ¿cuántas figuras de cada tipo se pueden formar?
#   Punto 5: obtener las figuras (con sus vértices) para poder dibujarlas.
#
# IDEA GENERAL:
#   Probamos TODAS las combinaciones de 3 puntos (para triángulos) o de
#   4 puntos (para rectángulos y cuadrados) con ciclos anidados, y para
#   cada combinación verificamos la figura usando el PRODUCTO PUNTO.
#
# Solo aritmetica entera (sin raices, sin librerias).
# Un punto es una tupla (x, y). Los puntos de una lista son distintos.
# =====================================================================


# ---------------------------------------------------------------
# Algoritmos auxiliares (costo O(1) cada uno)
# Son las "piezas pequeñas" que usan todos los algoritmos de abajo.
# ---------------------------------------------------------------

def dist_cuad(p, q):
    """Distancia al cuadrado entre p y q."""
    # Diferencia en x y diferencia en y entre los dos puntos
    dx = p[0] - q[0]
    dy = p[1] - q[1]
    # Pitágoras SIN sacar raíz: d² = dx² + dy².
    # Para comparar si dos lados son iguales basta comparar d², y así
    # nos ahorramos la raíz cuadrada (que daría decimales).
    return dx * dx + dy * dy


def prod_punto(v, p, q):
    """Producto punto de los vectores v->p y v->q (angulo en el vertice v).
    = 0 : angulo recto   > 0 : angulo agudo   < 0 : angulo obtuso"""
    # v es el VÉRTICE: el punto donde está el ángulo que queremos medir.
    # Los dos vectores salen de v hacia p y hacia q:
    #   v->p = (p[0] - v[0], p[1] - v[1])
    #   v->q = (q[0] - v[0], q[1] - v[1])
    # El producto punto es (x del primero * x del segundo) + (y * y).
    # Si da 0 los vectores son perpendiculares (ángulo de 90 grados).
    return (p[0] - v[0]) * (q[0] - v[0]) + (p[1] - v[1]) * (q[1] - v[1])


def es_rectangulo_ordenado(a, b, c, d):
    """Verdadero si a-b-c-d (en ese orden) tiene sus 4 angulos rectos."""
    # Los puntos vienen "en orden de recorrido": a-b-c-d y de d vuelve a a.
    # Revisamos el ángulo de cada esquina; si alguno NO es recto
    # (producto punto distinto de 0) ya no es rectángulo y salimos.
    # Ángulo en b, formado por a y c
    if prod_punto(b, a, c) != 0:
        return False
    # Ángulo en c, formado por b y d
    if prod_punto(c, b, d) != 0:
        return False
    # Ángulo en d, formado por c y a
    if prod_punto(d, c, a) != 0:
        return False
    # Ángulo en a, formado por d y b
    if prod_punto(a, d, b) != 0:
        return False
    # Pasó las 4 pruebas: los 4 ángulos son rectos, es un rectángulo
    return True


def es_rectangulo_4(p0, p1, p2, p3):
    """Verdadero si los 4 puntos forman un rectangulo en algun orden.
    Fijando p0, hay 3 ciclos distintos."""
    # Con 4 puntos sueltos no sabemos en qué orden van las esquinas.
    # Fijamos p0 y probamos cuál de los otros tres es el vértice OPUESTO
    # a p0. Eso da exactamente 3 recorridos distintos:
    #   p0-p1-p2-p3  (p2 es el opuesto)
    #   p0-p1-p3-p2  (p3 es el opuesto)
    #   p0-p2-p1-p3  (p1 es el opuesto)
    # Basta con que UNO de los tres sea rectángulo.
    return (es_rectangulo_ordenado(p0, p1, p2, p3)
            or es_rectangulo_ordenado(p0, p1, p3, p2)
            or es_rectangulo_ordenado(p0, p2, p1, p3))


def es_cuadrado_ordenado(a, b, c, d):
    """Rectangulo a-b-c-d con dos lados consecutivos iguales."""
    # Primero debe ser rectángulo...
    if not es_rectangulo_ordenado(a, b, c, d):
        return False
    # ...y además dos lados seguidos (a-b y b-c) deben medir lo mismo.
    # Comparamos las distancias al cuadrado.
    return dist_cuad(a, b) == dist_cuad(b, c)


def es_cuadrado_4(p0, p1, p2, p3):
    """Verdadero si los 4 puntos forman un cuadrado en algun orden."""
    # Igual que es_rectangulo_4: probamos los 3 recorridos posibles.
    return (es_cuadrado_ordenado(p0, p1, p2, p3)
            or es_cuadrado_ordenado(p0, p1, p3, p2)
            or es_cuadrado_ordenado(p0, p2, p1, p3))


def es_triangulo_rectangulo(a, b, c):
    """Verdadero si alguno de los 3 angulos es recto."""
    # Probamos el ángulo en cada uno de los tres vértices.
    # Basta con que uno de ellos dé producto punto 0.
    return (prod_punto(a, b, c) == 0
            or prod_punto(b, a, c) == 0
            or prod_punto(c, a, b) == 0)


def es_triangulo_acutangulo(a, b, c):
    """Verdadero si los 3 angulos son agudos."""
    # Los TRES ángulos deben ser agudos (producto punto positivo).
    # Si los 3 puntos estuvieran en línea recta, el punto del medio daría
    # un producto negativo, así que nunca se confunden con un acutángulo
    # (por eso no hace falta revisar la colinealidad aparte).
    return (prod_punto(a, b, c) > 0
            and prod_punto(b, a, c) > 0
            and prod_punto(c, a, b) > 0)


# ---------------------------------------------------------------
# Algoritmos del punto 2 (existencia de cada figura en la lista)
# Responden SOLO "sí" o "no": ¿existe al menos una figura de ese tipo?
# Se detienen apenas encuentran la primera (return True).
# ---------------------------------------------------------------

def existe_rectangulo(lista):
    # n = cantidad de puntos de la lista
    n = len(lista)
    # Cuatro ciclos anidados con i < j < k < l: recorren todos los grupos
    # de 4 puntos sin repetir ninguno. Cada ciclo se detiene antes para
    # dejar espacio a los que vienen después (i llega hasta n-4, j hasta
    # n-3, k hasta n-2 y l hasta n-1).
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    # Si estos 4 puntos forman un rectángulo, ya hay
                    # respuesta: sí existe
                    if es_rectangulo_4(lista[i], lista[j], lista[k], lista[l]):
                        return True
    # Se revisaron todos los grupos y ninguno fue rectángulo
    return False


def existe_cuadrado(lista):
    n = len(lista)
    # Mismos 4 ciclos que existe_rectangulo, pero preguntando por cuadrado
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    if es_cuadrado_4(lista[i], lista[j], lista[k], lista[l]):
                        return True
    return False


def existe_triangulo_rectangulo(lista):
    n = len(lista)
    # Tres ciclos anidados con i < j < k: todos los grupos de 3 puntos.
    # (i llega hasta n-3, j hasta n-2 y k hasta n-1)
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                # Si estos 3 puntos forman un triángulo rectángulo: sí existe
                if es_triangulo_rectangulo(lista[i], lista[j], lista[k]):
                    return True
    return False


def existe_triangulo_acutangulo(lista):
    n = len(lista)
    # Mismos 3 ciclos, preguntando por triángulo acutángulo
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                if es_triangulo_acutangulo(lista[i], lista[j], lista[k]):
                    return True
    return False


# ---------------------------------------------------------------
# Algoritmos del punto 3 (cuantas figuras de cada tipo se pueden formar)
# Un conjunto de 4 puntos forma a lo sumo un rectangulo (o cuadrado) y
# un conjunto de 3 puntos forma a lo sumo un triangulo, asi que basta
# contar los subconjuntos que cumplen la propiedad.
#
# Son iguales a los del punto 2, pero SIN detenerse: en vez de "return
# True" sumamos 1 a un contador y seguimos revisando todos los grupos.
# ---------------------------------------------------------------

def contar_rectangulos(lista):
    """Cuenta los rectangulos (los cuadrados cuentan como rectangulos)."""
    n = len(lista)
    # contador empieza en 0 y sube 1 por cada grupo de 4 que sea rectángulo
    contador = 0
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    if es_rectangulo_4(lista[i], lista[j], lista[k], lista[l]):
                        contador = contador + 1
    return contador


def contar_cuadrados(lista):
    n = len(lista)
    contador = 0
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    # Cuenta 1 por cada grupo de 4 puntos que sea cuadrado
                    if es_cuadrado_4(lista[i], lista[j], lista[k], lista[l]):
                        contador = contador + 1
    return contador


def contar_triangulos_rectangulos(lista):
    n = len(lista)
    contador = 0
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                # Cuenta 1 por cada grupo de 3 puntos con un ángulo recto
                if es_triangulo_rectangulo(lista[i], lista[j], lista[k]):
                    contador = contador + 1
    return contador


def contar_triangulos_acutangulos(lista):
    n = len(lista)
    contador = 0
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                # Cuenta 1 por cada grupo de 3 puntos con 3 ángulos agudos
                if es_triangulo_acutangulo(lista[i], lista[j], lista[k]):
                    contador = contador + 1
    return contador


def contar_figuras(lista):
    """Retorna (rectangulos, cuadrados, t_acutangulos, t_rectangulos)."""
    # Junta las cuatro cuentas en una tupla de 4 números
    return (contar_rectangulos(lista),
            contar_cuadrados(lista),
            contar_triangulos_acutangulos(lista),
            contar_triangulos_rectangulos(lista))


# ---------------------------------------------------------------
# Algoritmos del punto 5 (obtener las figuras para poder dibujarlas)
# Cada figura es un diccionario {"tipo": nombre, "puntos": [vertices]}.
# Los vertices de rectangulos y cuadrados quedan en orden de recorrido
# (A-B-C-D), asi se pueden unir con lineas consecutivas.
#
# Para DIBUJAR no basta con saber cuántas figuras hay: necesitamos los
# vértices de cada una. Estas funciones los devuelven.
# ---------------------------------------------------------------

def ordenar_rectangulo(p0, p1, p2, p3):
    """Retorna los 4 puntos en orden de recorrido si forman un rectangulo,
    o None si no lo forman."""
    # Prueba los mismos 3 recorridos que es_rectangulo_4, pero en vez de
    # responder True/False devuelve la lista de puntos en el orden en que
    # sí forman el rectángulo (así se pueden unir con líneas seguidas).
    if es_rectangulo_ordenado(p0, p1, p2, p3):
        return [p0, p1, p2, p3]
    if es_rectangulo_ordenado(p0, p1, p3, p2):
        return [p0, p1, p3, p2]
    if es_rectangulo_ordenado(p0, p2, p1, p3):
        return [p0, p2, p1, p3]
    # Ningún recorrido sirvió: no es rectángulo
    return None


def ordenar_cuadrado(p0, p1, p2, p3):
    """Igual que ordenar_rectangulo, pero para cuadrados."""
    if es_cuadrado_ordenado(p0, p1, p2, p3):
        return [p0, p1, p2, p3]
    if es_cuadrado_ordenado(p0, p1, p3, p2):
        return [p0, p1, p3, p2]
    if es_cuadrado_ordenado(p0, p2, p1, p3):
        return [p0, p2, p1, p3]
    return None


def listar_rectangulos(lista):
    n = len(lista)
    # figuras guardará un diccionario por cada rectángulo encontrado
    figuras = []
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    # orden = los 4 puntos en orden de recorrido, o None
                    orden = ordenar_rectangulo(lista[i], lista[j],
                                               lista[k], lista[l])
                    # Si sí era rectángulo, guardamos su tipo y sus vértices
                    if orden is not None:
                        figuras.append({"tipo": "Rectángulo", "puntos": orden})
    return figuras


def listar_cuadrados(lista):
    n = len(lista)
    figuras = []
    for i in range(0, n - 3):
        for j in range(i + 1, n - 2):
            for k in range(j + 1, n - 1):
                for l in range(k + 1, n):
                    orden = ordenar_cuadrado(lista[i], lista[j],
                                             lista[k], lista[l])
                    if orden is not None:
                        figuras.append({"tipo": "Cuadrado", "puntos": orden})
    return figuras


def listar_triangulos_rectangulos(lista):
    n = len(lista)
    figuras = []
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                # En un triángulo el orden de los 3 vértices no importa,
                # así que guardamos los puntos tal como salen de la lista
                if es_triangulo_rectangulo(lista[i], lista[j], lista[k]):
                    figuras.append({"tipo": "Triángulo rectángulo",
                                    "puntos": [lista[i], lista[j], lista[k]]})
    return figuras


def listar_triangulos_acutangulos(lista):
    n = len(lista)
    figuras = []
    for i in range(0, n - 2):
        for j in range(i + 1, n - 1):
            for k in range(j + 1, n):
                if es_triangulo_acutangulo(lista[i], lista[j], lista[k]):
                    figuras.append({"tipo": "Triángulo acutángulo",
                                    "puntos": [lista[i], lista[j], lista[k]]})
    return figuras


# ---------------------------------------------------------------
# Prueba rapida
# Este bloque solo se ejecuta si corres este archivo directamente
# (py figuras.py). No se ejecuta cuando otro archivo lo importa.
# ---------------------------------------------------------------
if __name__ == "__main__":
    from puntos import LISTAS_DE_PUNTOS

    numero = 1
    # Para cada lista de prueba imprime si existe cada figura (True/False)
    # y cuántas hay, después de la flecha "->"
    for lista in LISTAS_DE_PUNTOS:
        r, c, ta, tr = contar_figuras(lista)
        print("Lista", numero, lista)
        print("  Rectangulo:          ", existe_rectangulo(lista), "->", r)
        print("  Cuadrado:            ", existe_cuadrado(lista), "->", c)
        print("  Triangulo acutangulo:", existe_triangulo_acutangulo(lista), "->", ta)
        print("  Triangulo rectangulo:", existe_triangulo_rectangulo(lista), "->", tr)
        numero = numero + 1
