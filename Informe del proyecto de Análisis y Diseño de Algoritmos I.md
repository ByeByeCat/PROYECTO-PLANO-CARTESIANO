# Proyecto de Análisis y Diseño de Algoritmos I

**Plano cartesiano y figuras geométricas**

Estudiante: Bryan (completar nombre completo), Tecnología en Desarrollo de Software, Universidad del Valle

Profesor: Julián Andrés Rodas Laverde

Fecha: diciembre de 2026

## 1. Introducción

Un profesor de matemáticas de séptimo grado necesita una herramienta para trabajar el plano cartesiano y las figuras geométricas de forma dinámica con sus estudiantes. El programa recibe listas de puntos, determina qué figuras se pueden formar con ellos (rectángulo, cuadrado, triángulo acutángulo y triángulo rectángulo), las cuenta, las dibuja y calcula sus áreas.

Este informe presenta, para cada requerimiento del enunciado, el pseudocódigo de los algoritmos, su prueba de escritorio con dos tamaños de entrada (n = 4 y n = 5) y su costo.

## 2. Decisiones de diseño

- **Lenguaje:** Python 3. La librería tkinter se usa únicamente para trazar (líneas, círculos y texto). Todo cálculo se hace a mano.
- **Sin librerías que minimicen el análisis algorítmico:** las combinaciones de puntos se recorren con ciclos anidados propios (sin itertools), el ordenamiento es un merge sort propio (sin sorted ni sort) y la geometría se calcula sin numpy ni shapely.
- **Aritmética entera:** los puntos tienen coordenadas enteras. Los ángulos se verifican con productos punto y las longitudes con distancias al cuadrado, así que no hay raíces cuadradas ni errores de decimales.
- **Puntos y listas:** un punto es una tupla (x, y). Los puntos de una lista son distintos.
- **Herramienta geométrica base:** el producto punto en un vértice V con los puntos P y Q, definido como prodPunto(V,P,Q) = (P.x − V.x)(Q.x − V.x) + (P.y − V.y)(Q.y − V.y). Vale 0 si el ángulo en V es recto, es positivo si es agudo y negativo si es obtuso.
- **Convención sobre el cuadrado:** un cuadrado se cuenta también como rectángulo, que es lo correcto matemáticamente. Si se prefiere separar ambos, basta agregar la condición de que el rectángulo no sea cuadrado.
- **Notación:** Pᵢ es el punto en la posición i de la lista (se empieza en 0). C(n,k) es el número de combinaciones de k elementos tomados de n. f es el número de figuras de una lista.

## 3. Punto 1: listas de puntos (0,2 puntos)

Cada lista es una lista de tuplas (x, y) con coordenadas enteras. Hay cinco listas de prueba, cada una con al menos cuatro puntos, y todas se agrupan en una colección para que el menú del programa pueda escoger cuál proyectar.

| Lista | Puntos | Propósito |
| --- | --- | --- |
| 1 | (1,1) (1,5) (5,1) (1,-2) (5,-2) | Puntos de la Figura 2 del enunciado |
| 2 | (3,20) (14,9) (4,5) (3,2) (15,2) (-4,-5) (7,-5) (24,-5) (7,-24) | Puntos de la Figura 1 del enunciado (nueve puntos, coordenadas grandes y negativas) |
| 3 | (-3,-3) (1,-3) (1,1) (-3,1) (6,5) | Un cuadrado de lado 4 y un punto aislado |
| 4 | (0,0) (4,0) (2,3) (-2,-5) | Un triángulo acutángulo claro: (0,0), (4,0), (2,3) |
| 5 | (0,0) (1,1) (2,2) (3,3) | Puntos colineales, no se puede formar ninguna figura |

**Costo:** este punto no tiene un algoritmo, solo datos. Acceder a un punto o a una lista es O(1).

## 4. Punto 2: determinar si se puede formar cada figura (1,5 puntos)

### 4.1 Idea de solución

- **Rectángulo:** cuatro puntos en cierto orden A-B-C-D con los cuatro ángulos rectos. Como no se conoce el orden, se fija un punto y se prueban los tres ciclos posibles.
- **Cuadrado:** un rectángulo con dos lados consecutivos iguales (se comparan distancias al cuadrado).
- **Triángulo rectángulo:** algún producto punto es 0.
- **Triángulo acutángulo:** los tres productos punto son positivos. Con puntos distintos, tres puntos colineales nunca cumplen esto, así que no hace falta revisar la colinealidad aparte.
- Las combinaciones se recorren con ciclos anidados i < j < k < l.

### 4.2 Pseudocódigo de los algoritmos auxiliares

```
prodPunto(V, P, Q)
  retornar (P.x-V.x)*(Q.x-V.x) + (P.y-V.y)*(Q.y-V.y)

distCuad(P, Q)
  retornar (P.x-Q.x)^2 + (P.y-Q.y)^2

esRectanguloOrdenado(A, B, C, D)
  si prodPunto(B,A,C) ≠ 0 entonces retornar falso
  si prodPunto(C,B,D) ≠ 0 entonces retornar falso
  si prodPunto(D,C,A) ≠ 0 entonces retornar falso
  si prodPunto(A,D,B) ≠ 0 entonces retornar falso
  retornar verdadero

esRectangulo4(P0, P1, P2, P3)
  retornar esRectanguloOrdenado(P0,P1,P2,P3) o esRectanguloOrdenado(P0,P1,P3,P2)
           o esRectanguloOrdenado(P0,P2,P1,P3)

esCuadradoOrdenado(A, B, C, D)
  si no esRectanguloOrdenado(A,B,C,D) entonces retornar falso
  retornar distCuad(A,B) = distCuad(B,C)

esCuadrado4(P0, P1, P2, P3)
  igual a esRectangulo4, usando esCuadradoOrdenado

esTrianguloRectangulo(A, B, C)
  retornar prodPunto(A,B,C)=0 o prodPunto(B,A,C)=0 o prodPunto(C,A,B)=0

esTrianguloAcutangulo(A, B, C)
  retornar prodPunto(A,B,C)>0 y prodPunto(B,A,C)>0 y prodPunto(C,A,B)>0
```

### 4.3 Pseudocódigo de los algoritmos principales

```
existeRectangulo(L, n)
  Pre: L tiene n ≥ 4 puntos distintos
  Pos: verdadero sii hay 4 puntos de L que forman un rectángulo
  para i desde 0 hasta n-4
    para j desde i+1 hasta n-3
      para k desde j+1 hasta n-2
        para l desde k+1 hasta n-1
          si esRectangulo4(L[i],L[j],L[k],L[l]) entonces retornar verdadero
  retornar falso
```

`existeCuadrado` es idéntico, cambiando `esRectangulo4` por `esCuadrado4`.

```
existeTrianguloRectangulo(L, n)
  Pre: L tiene n ≥ 3 puntos distintos
  Pos: verdadero sii hay 3 puntos de L que forman un triángulo rectángulo
  para i desde 0 hasta n-3
    para j desde i+1 hasta n-2
      para k desde j+1 hasta n-1
        si esTrianguloRectangulo(L[i],L[j],L[k]) entonces retornar verdadero
  retornar falso
```

`existeTrianguloAcutangulo` es idéntico, cambiando la función auxiliar.

**Invariante de los ciclos:** al iniciar cada iteración, ninguna de las combinaciones ya revisadas forma la figura. Si los ciclos terminan sin retornar, se revisaron todas las combinaciones y la respuesta es falso.

### 4.4 Costo

| Algoritmo | Mejor caso | Peor caso (la figura no existe) |
| --- | --- | --- |
| Auxiliares | O(1) | O(1) |
| existeRectangulo y existeCuadrado | O(1) | C(n,4) · 3 ciclos · c, es decir O(n⁴) |
| existeTrianguloRectangulo y existeTrianguloAcutangulo | O(1) | C(n,3) · c, es decir O(n³) |

Cada auxiliar tiene costo constante: prodPunto hace 7 operaciones aritméticas y distCuad hace 5. En el peor caso se revisan C(4,4) = 1 y C(5,4) = 5 combinaciones de cuatro puntos, y C(4,3) = 4 y C(5,3) = 10 combinaciones de tres puntos, para n = 4 y n = 5.

### 4.5 Pruebas de escritorio

**existeRectangulo, n = 5, Lista 1:** P0(1,1), P1(1,5), P2(5,1), P3(1,-2), P4(5,-2).

| (i,j,k,l) | Los tres ciclos: primer prodPunto(B,A,C) | Resultado |
| --- | --- | --- |
| (0,1,2,3) | 16, 28, 16 | Ningún ciclo es rectángulo |
| (0,1,2,4) | 16, 28, 16 | Ningún ciclo es rectángulo |
| (0,1,3,4) | 28, 28, 21 | Ningún ciclo es rectángulo |
| (0,2,3,4) | Ciclo 1: 16, no. Ciclo 2 (P0,P2,P4,P3): los cuatro productos punto valen 0 | Verdadero |

**existeRectangulo, n = 4, Lista 5 (colineales):** solo existe la combinación (0,1,2,3). Los tres ciclos dan -2, -4 y 4, todos distintos de 0. El resultado es falso.

**existeCuadrado, n = 4, Lista 4:** en (0,1,2,3) los tres ciclos dan 8, 24 y 5. El resultado es falso.

**existeCuadrado, n = 5, Lista 1:** las combinaciones (0,1,2,3), (0,1,2,4) y (0,1,3,4) fallan igual que en la tabla anterior. En (0,2,3,4) el ciclo (P0,P2,P4,P3) sí es rectángulo, pero distCuad(P0,P2) = 16 y distCuad(P2,P4) = 9, así que no es cuadrado; los otros dos ciclos dan 16 y 9. En (1,2,3,4) los ciclos dan 4, -12 y 21. El resultado es falso: hay rectángulo, pero no cuadrado. Con la Lista 3 (n = 5), la primera iteración (0,1,2,3) tiene los cuatro productos punto en 0 y distCuad(P0,P1) = 16 = distCuad(P1,P2), así que el resultado es verdadero.

**existeTrianguloRectangulo, n = 4, Lista 4:** P0(0,0), P1(4,0), P2(2,3), P3(-2,-5).

| (i,j,k) | prodPunto en A, B, C |
| --- | --- |
| (0,1,2) | 8, 8, 5 |
| (0,1,3) | -8, 24, 37 |
| (0,2,3) | -19, 32, 48 |
| (1,2,3) | -3, 16, 64 |

Ninguno vale 0, así que el resultado es falso.

**existeTrianguloRectangulo, n = 5, Lista 1:** en (0,1,2), prodPunto(P0,P1,P2) = (0,4)·(4,0) = 0. El resultado es verdadero en la primera iteración.

**existeTrianguloAcutangulo, n = 4, Lista 4:** en (0,1,2) los productos son 8, 8 y 5, todos positivos. El resultado es verdadero en la primera iteración.

**existeTrianguloAcutangulo, n = 5, Lista 1:** se evalúa hasta el primer valor no positivo de cada triple.

| (i,j,k) | Productos punto evaluados | ¿Acutángulo? |
| --- | --- | --- |
| (0,1,2) | 0 | No |
| (0,1,3) | -12 | No |
| (0,1,4) | -12 | No |
| (0,2,3) | 0 | No |
| (0,2,4) | 16, 0 | No |
| (0,3,4) | 9, 0 | No |
| (1,2,3) | 28, 4, 21 | Sí |

El resultado es verdadero en la iteración 7.

### 4.6 Resultados en las cinco listas

| Lista | Rectángulo | Cuadrado | Triángulo acutángulo | Triángulo rectángulo |
| --- | --- | --- | --- | --- |
| 1 | Sí | No | Sí | Sí |
| 2 | No | No | Sí | Sí |
| 3 | Sí | Sí | Sí | Sí |
| 4 | No | No | Sí | No |
| 5 | No | No | No | No |

## 5. Punto 3: cuántas figuras se pueden formar de cada tipo (0,8 puntos)

### 5.1 Idea de solución

Un conjunto de 4 puntos forma como máximo un rectángulo, y un conjunto de 3 puntos forma como máximo un triángulo. Por eso basta recorrer todas las combinaciones con los mismos ciclos del punto 2 y sumar 1 cada vez que la combinación cumple. La diferencia con el punto 2 es que aquí no hay salida anticipada: siempre se revisan todas las combinaciones. Se reutilizan los mismos algoritmos auxiliares.

### 5.2 Pseudocódigo

```
contarRectangulos(L, n)
  Pre: L tiene n ≥ 4 puntos distintos
  Pos: retorna cuántos subconjuntos de 4 puntos de L forman un rectángulo
  contador ← 0
  para i desde 0 hasta n-4
    para j desde i+1 hasta n-3
      para k desde j+1 hasta n-2
        para l desde k+1 hasta n-1
          si esRectangulo4(L[i],L[j],L[k],L[l]) entonces contador ← contador + 1
  retornar contador
```

`contarCuadrados` es idéntico, cambiando `esRectangulo4` por `esCuadrado4`.

```
contarTriangulosRectangulos(L, n)
  Pre: L tiene n ≥ 3 puntos distintos
  Pos: retorna cuántos subconjuntos de 3 puntos de L forman un triángulo rectángulo
  contador ← 0
  para i desde 0 hasta n-3
    para j desde i+1 hasta n-2
      para k desde j+1 hasta n-1
        si esTrianguloRectangulo(L[i],L[j],L[k]) entonces contador ← contador + 1
  retornar contador
```

`contarTriangulosAcutangulos` es idéntico, cambiando la función auxiliar.

```
contarFiguras(L, n)
  retornar (contarRectangulos(L,n), contarCuadrados(L,n),
            contarTriangulosAcutangulos(L,n), contarTriangulosRectangulos(L,n))
```

**Invariante de los ciclos:** al iniciar cada iteración, contador es la cantidad de combinaciones ya revisadas que cumplen la figura. Al terminar los ciclos se revisaron todas, así que contador es el resultado.

### 5.3 Costo

| Algoritmo | Mejor caso | Peor caso |
| --- | --- | --- |
| contarRectangulos y contarCuadrados | Θ(n⁴) | Θ(n⁴) |
| contarTriangulosRectangulos y contarTriangulosAcutangulos | Θ(n³) | Θ(n³) |
| contarFiguras | Θ(n⁴) | Θ(n⁴) |

Como no hay salida anticipada, el mejor y el peor caso coinciden. Para rectángulos y cuadrados, T(n) = C(n,4) · c₁ con c₁ constante. Para triángulos, T(n) = C(n,3) · c₂. contarFiguras suma las cuatro funciones y domina el término n⁴.

### 5.4 Pruebas de escritorio

**contarRectangulos y contarCuadrados, n = 4:** lista (-3,-3), (1,-3), (1,1), (-3,1), que son los cuatro primeros puntos de la Lista 3. Hay una sola combinación (0,1,2,3). En el primer ciclo los cuatro productos punto valen 0 y distCuad(P0,P1) = 16 = distCuad(P1,P2). Resultado: 1 rectángulo y 1 cuadrado.

**contarRectangulos y contarCuadrados, n = 5, Lista 1:**

| (i,j,k,l) | ¿Rectángulo? | ¿Cuadrado? | contRect | contCuad |
| --- | --- | --- | --- | --- |
| (0,1,2,3) | No | No | 0 | 0 |
| (0,1,2,4) | No | No | 0 | 0 |
| (0,1,3,4) | No | No | 0 | 0 |
| (0,2,3,4) | Sí (ciclo P0,P2,P4,P3) | No (16 ≠ 9) | 1 | 0 |
| (1,2,3,4) | No | No | 1 | 0 |

Resultado: 1 rectángulo y 0 cuadrados.

**Triángulos, n = 4, Lista 4:**

| (i,j,k) | prodPunto en A, B, C | Clasificación |
| --- | --- | --- |
| (0,1,2) | 8, 8, 5 | Acutángulo |
| (0,1,3) | -8, 24, 37 | Ninguno |
| (0,2,3) | -19, 32, 48 | Ninguno |
| (1,2,3) | -3, 16, 64 | Ninguno |

Resultado: 0 triángulos rectángulos y 1 acutángulo.

**Triángulos, n = 5, Lista 1:**

| (i,j,k) | prodPunto en A, B, C | Clasificación |
| --- | --- | --- |
| (0,1,2) | 0, 16, 16 | Rectángulo |
| (0,1,3) | -12, 28, 21 | Ninguno |
| (0,1,4) | -12, 28, 37 | Ninguno |
| (0,2,3) | 0, 16, 9 | Rectángulo |
| (0,2,4) | 16, 0, 9 | Rectángulo |
| (0,3,4) | 9, 0, 16 | Rectángulo |
| (1,2,3) | 28, 4, 21 | Acutángulo |
| (1,2,4) | 44, -12, 21 | Ninguno |
| (1,3,4) | 49, 0, 16 | Rectángulo |
| (2,3,4) | 9, 16, 0 | Rectángulo |

Resultado: 6 triángulos rectángulos y 1 acutángulo. La tabla muestra los tres productos punto completos para que se vea el cálculo; en el código, esTrianguloAcutangulo se detiene en el primer valor no positivo.

### 5.5 Resultados en las cinco listas

| Lista | Rectángulos | Cuadrados | T. acutángulos | T. rectángulos |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 6 |
| 2 | 0 | 0 | 21 | 4 |
| 3 | 1 | 1 | 1 | 4 |
| 4 | 0 | 0 | 1 | 0 |
| 5 | 0 | 0 | 0 | 0 |

En la Lista 3, el rectángulo y el cuadrado son el mismo conjunto de cuatro puntos, porque el cuadrado se cuenta también como rectángulo.

## 6. Punto 4: plano cartesiano y puntos (0,5 puntos)

### 6.1 Idea de solución

tkinter solo traza líneas, círculos y texto. Todo lo demás se calcula a mano:

- **Límite:** el mayor valor absoluto entre todas las coordenadas, más 1. Así ningún punto queda en el borde y el límite nunca es 0.
- **Paso de las marcas:** empieza en 1 y se duplica mientras haya más de 30 marcas por semieje. Así el plano sigue legible aunque las coordenadas sean grandes.
- **Escala:** píxeles por unidad = 300 / límite. La ventana mide 700 × 700 píxeles, el origen queda en el píxel (350, 350) y hay un margen de 50 píxeles.
- **Conversión a píxel:** px = 350 + x · escala y py = 350 − y · escala. Se resta porque el eje y de la pantalla crece hacia abajo.

### 6.2 Pseudocódigo

```
calcularLimite(L, n)
  Pre: L tiene n ≥ 1 puntos
  Pos: retorna (mayor valor absoluto de las coordenadas de L) + 1
  mayor ← 0
  para i desde 0 hasta n-1
    si abs(L[i].x) > mayor entonces mayor ← abs(L[i].x)
    si abs(L[i].y) > mayor entonces mayor ← abs(L[i].y)
  retornar mayor + 1

calcularPaso(limite)
  paso ← 1
  mientras limite div paso > 30
    paso ← paso * 2
  retornar paso

aPixel(x, y, escala)
  retornar (350 + x*escala, 350 - y*escala)

dibujarPlano(limite, paso, escala)
  trazar eje x y eje y, de -limite*escala a +limite*escala
  k ← limite div paso
  t ← -k*paso
  mientras t ≤ k*paso
    trazar marca en el eje x en 350 + t*escala
    trazar marca en el eje y en 350 - t*escala
    t ← t + paso

dibujarPuntos(L, n, escala)
  para i desde 0 hasta n-1
    (px, py) ← aPixel(L[i].x, L[i].y, escala)
    pintar un círculo en (px, py)
    escribir la etiqueta (x,y) junto al punto

dibujarPlanoYPuntos(L, n)
  limite ← calcularLimite(L, n)
  paso   ← calcularPaso(limite)
  escala ← 300 / limite
  dibujarPlano(limite, paso, escala)
  dibujarPuntos(L, n, escala)
  retornar escala
```

### 6.3 Costo

| Algoritmo | Costo |
| --- | --- |
| calcularLimite | Θ(n) |
| calcularPaso | O(log limite) |
| aPixel | O(1) |
| dibujarPlano | O(limite / paso), que es a lo sumo 61 marcas por eje, es decir O(1) |
| dibujarPuntos | Θ(n) |
| dibujarPlanoYPuntos | Θ(n), más el término logarítmico, que es despreciable |

dibujarPlano es constante porque el paso se elige justamente para que nunca haya más de 30 marcas por semieje. Si las marcas fueran siempre de 1 en 1, su costo dependería del tamaño de las coordenadas.

### 6.4 Pruebas de escritorio

**calcularLimite, n = 4, Lista 5:** (0,0), (1,1), (2,2), (3,3).

| i | Punto | abs(x) | abs(y) | mayor |
| --- | --- | --- | --- | --- |
| inicio |  |  |  | 0 |
| 0 | (0,0) | 0 | 0 | 0 |
| 1 | (1,1) | 1 | 1 | 1 |
| 2 | (2,2) | 2 | 2 | 2 |
| 3 | (3,3) | 3 | 3 | 3 |

El resultado es 3 + 1 = 4.

**calcularLimite, n = 5, Lista 1:** (1,1), (1,5), (5,1), (1,-2), (5,-2).

| i | Punto | abs(x) | abs(y) | mayor |
| --- | --- | --- | --- | --- |
| inicio |  |  |  | 0 |
| 0 | (1,1) | 1 | 1 | 1 |
| 1 | (1,5) | 1 | 5 | 5 |
| 2 | (5,1) | 5 | 1 | 5 |
| 3 | (1,-2) | 1 | 2 | 5 |
| 4 | (5,-2) | 5 | 2 | 5 |

El resultado es 5 + 1 = 6.

**calcularPaso:**

| limite | Iteraciones | paso |
| --- | --- | --- |
| 6 | 6 div 1 = 6 ≤ 30, no entra al ciclo | 1 |
| 100 | 100 > 30, paso 2; 50 > 30, paso 4; 25 ≤ 30, termina | 4 |

**aPixel, Lista 1:** con límite 6, la escala es 300 / 6 = 50 píxeles por unidad.

| Punto | px = 350 + x · 50 | py = 350 − y · 50 |
| --- | --- | --- |
| (5,-2) | 600 | 450 |
| (1,5) | 400 | 100 |

**aPixel, n = 4, Lista 4, punto (-2,-5):** con límite 6 y escala 50, px = 350 − 100 = 250 y py = 350 + 250 = 600.

## 7. Punto 5: dibujar las figuras y menú (0,5 puntos)

### 7.1 Idea de solución

Para dibujar las figuras hay que obtenerlas, no solo contarlas. Cada figura es un registro con su tipo y sus vértices. Los vértices de rectángulos y cuadrados se guardan en orden de recorrido (A-B-C-D) para poder unirlos con líneas consecutivas. El programa principal ofrece un menú para escoger la lista de puntos y el conjunto de figuras a proyectar: solo puntos, rectángulos, cuadrados, triángulos acutángulos, triángulos rectángulos o todas. Se dibuja sobre el plano del punto 4, usando la misma escala.

### 7.2 Pseudocódigo

```
ordenarRectangulo(P0, P1, P2, P3)
  si esRectanguloOrdenado(P0,P1,P2,P3) entonces retornar [P0,P1,P2,P3]
  si esRectanguloOrdenado(P0,P1,P3,P2) entonces retornar [P0,P1,P3,P2]
  si esRectanguloOrdenado(P0,P2,P1,P3) entonces retornar [P0,P2,P1,P3]
  retornar nulo
```

`ordenarCuadrado` es igual, usando `esCuadradoOrdenado`.

```
listarRectangulos(L, n)
  Pre: L tiene n ≥ 4 puntos distintos
  Pos: retorna todas las figuras rectángulo de L, con sus vértices en orden
  figuras ← lista vacía
  para i desde 0 hasta n-4
    para j desde i+1 hasta n-3
      para k desde j+1 hasta n-2
        para l desde k+1 hasta n-1
          orden ← ordenarRectangulo(L[i],L[j],L[k],L[l])
          si orden ≠ nulo entonces agregar (Rectángulo, orden) a figuras
  retornar figuras
```

`listarCuadrados` usa `ordenarCuadrado`. `listarTriangulosRectangulos` y `listarTriangulosAcutangulos` usan tres ciclos y guardan \[L\[i\], L\[j\], L\[k\]\].

```
dibujarFigura(puntos, v, escala, color)
  para i desde 0 hasta v-1
    (x1,y1) ← aPixel(puntos[i], escala)
    (x2,y2) ← aPixel(puntos[(i+1) mod v], escala)
    trazar línea de (x1,y1) a (x2,y2)

dibujarFiguras(figuras, f, escala)
  para cada figura en figuras
    dibujarFigura(figura.puntos, cantidad de puntos de la figura, escala, color de su tipo)

obtenerFiguras(L, n, opcion)
  figuras ← lista vacía
  si opcion es Rectángulos o Todas       entonces figuras ← figuras + listarRectangulos(L,n)
  si opcion es Cuadrados o Todas         entonces figuras ← figuras + listarCuadrados(L,n)
  si opcion es T. acutángulos o Todas    entonces figuras ← figuras + listarTriangulosAcutangulos(L,n)
  si opcion es T. rectángulos o Todas    entonces figuras ← figuras + listarTriangulosRectangulos(L,n)
  retornar figuras

dibujarSeleccion(L, n, opcion)
  escala ← dibujarPlanoYPuntos(L, n)
  figuras ← obtenerFiguras(L, n, opcion)
  dibujarFiguras(figuras, cantidad de figuras, escala)
```

### 7.3 Costo

| Algoritmo | Costo |
| --- | --- |
| ordenarRectangulo y ordenarCuadrado | O(1) |
| listarRectangulos y listarCuadrados | Θ(n⁴) |
| listarTriangulosRectangulos y listarTriangulosAcutangulos | Θ(n³) |
| dibujarFigura | O(v) con v = 3 o 4, es decir O(1) |
| dibujarFiguras | Θ(f) |
| dibujarSeleccion | Θ(n) del plano, más el costo de listar, más Θ(f) |

En total, dibujarSeleccion cuesta Θ(n⁴) si la opción incluye rectángulos o cuadrados, y Θ(n³) si solo incluye triángulos. El número de figuras f está acotado por C(n,4) + C(n,3), así que el dibujo nunca domina sobre el listado.

### 7.4 Pruebas de escritorio

**Listar, n = 4:** lista (-3,-3), (1,-3), (1,1), (-3,1), los cuatro primeros puntos de la Lista 3. En la combinación (0,1,2,3), el primer ciclo ya es rectángulo. listarRectangulos retorna \[Rectángulo: (-3,-3), (1,-3), (1,1), (-3,1)\].

**Listar, n = 4, Lista 4:** listarTriangulosAcutangulos retorna \[(0,0), (4,0), (2,3)\] y listarTriangulosRectangulos retorna la lista vacía.

**Listar, n = 5, Lista 1:**

- listarRectangulos: solo la combinación (0,2,3,4) cumple, con el ciclo (P0,P2,P4,P3). Retorna \[(1,1), (5,1), (5,-2), (1,-2)\].
- listarTriangulosRectangulos: 6 figuras, en las combinaciones (0,1,2), (0,2,3), (0,2,4), (0,3,4), (1,3,4) y (2,3,4). El primero es \[(1,1), (1,5), (5,1)\].
- listarTriangulosAcutangulos: 1 figura, la combinación (1,2,3), es decir \[(1,5), (5,1), (1,-2)\].

**dibujarFigura, v = 4, escala = 50, rectángulo de la Lista 1:**

| i | Vértice | Píxel | Siguiente | Línea |
| --- | --- | --- | --- | --- |
| 0 | (1,1) | (400,300) | (5,1), píxel (600,300) | (400,300) a (600,300) |
| 1 | (5,1) | (600,300) | (5,-2), píxel (600,450) | (600,300) a (600,450) |
| 2 | (5,-2) | (600,450) | (1,-2), píxel (400,450) | (600,450) a (400,450) |
| 3 | (1,-2) | (400,450) | (1,1), píxel (400,300) | (400,450) a (400,300) |

**dibujarFigura, v = 3, escala = 50, triángulo acutángulo de la Lista 1:** los vértices (1,5), (5,1) y (1,-2) están en los píxeles (400,100), (600,300) y (400,450). Se trazan tres líneas: (400,100) a (600,300), (600,300) a (400,450) y (400,450) a (400,100).

### 7.5 Resultados del menú

Cantidad de figuras dibujadas por lista y opción:

| Lista | Rectángulos | Cuadrados | T. acutángulos | T. rectángulos | Todas |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | 0 | 1 | 6 | 8 |
| 2 | 0 | 0 | 21 | 4 | 25 |
| 3 | 1 | 1 | 1 | 4 | 7 |
| 4 | 0 | 0 | 1 | 0 | 1 |
| 5 | 0 | 0 | 0 | 0 | 0 |

Los dibujos obtenidos coinciden con la Figura 2 del enunciado: con solo rectángulos de la Lista 1 se ve el rectángulo y el punto (1,5) suelto, y con todas las figuras se ven los triángulos y el rectángulo juntos.

## 8. Punto 6: áreas, registros y ordenamiento (1,5 puntos)

### 8.1 Idea de solución

- **Área:** fórmula del topógrafo (shoelace) con enteros. Se suma x\_i · y\_{i+1} − x\_{i+1} · y\_i sobre los vértices en orden, se toma el valor absoluto y se divide entre 2. Sirve para triángulos y para rectángulos o cuadrados, porque sus vértices ya quedan en orden de recorrido. Con coordenadas enteras, el área es un entero o un entero más 0,5, así que no hay errores de decimales.
- **Dato por figura:** un registro con identificador, tipo, área y puntos. Los identificadores son R1, R2, ... (rectángulos), C1, ... (cuadrados), TA1, ... (triángulos acutángulos) y TR1, ... (triángulos rectángulos), numerados en el orden en que se generan.
- **Ordenamiento:** merge sort escrito a mano. Su costo es Θ(f log f) con f figuras, mejor que un ordenamiento cuadrático. Es estable: a igual área, las figuras conservan el orden en que se generaron.

### 8.2 Pseudocódigo

```
areaPoligono(puntos, v)
  suma ← 0
  para i desde 0 hasta v-1
    j ← (i+1) mod v
    suma ← suma + puntos[i].x*puntos[j].y - puntos[j].x*puntos[i].y
  si suma < 0 entonces suma ← -suma
  retornar suma / 2

crearRegistros(L, n)
  registros ← lista vacía
  para cada grupo (prefijo, figuras) en
        (R, listarRectangulos(L,n)), (C, listarCuadrados(L,n)),
        (TA, listarTriangulosAcutangulos(L,n)), (TR, listarTriangulosRectangulos(L,n))
    contador ← 0
    para cada figura en figuras
      contador ← contador + 1
      agregar a registros {id: prefijo+contador, tipo: figura.tipo,
                           area: areaPoligono(figura.puntos), puntos: figura.puntos}
  retornar registros
```

```
mezclar(A, izq, medio, der)
  I ← copia de A[izq..medio];  D ← copia de A[medio+1..der]
  i ← 0;  j ← 0;  k ← izq
  mientras i < tamaño de I y j < tamaño de D
    si I[i].area ≤ D[j].area entonces A[k] ← I[i]; i ← i+1
    sino                              A[k] ← D[j]; j ← j+1
    k ← k+1
  mientras i < tamaño de I:  A[k] ← I[i]; i ← i+1; k ← k+1
  mientras j < tamaño de D:  A[k] ← D[j]; j ← j+1; k ← k+1

ordenarMezcla(A, izq, der)
  Pre: A[izq..der] contiene registros con área
  Pos: A[izq..der] queda ordenado de menor a mayor área
  si izq < der entonces
    medio ← (izq + der) div 2
    ordenarMezcla(A, izq, medio)
    ordenarMezcla(A, medio+1, der)
    mezclar(A, izq, medio, der)

figurasOrdenadasPorArea(L, n)
  registros ← crearRegistros(L, n)
  ordenarMezcla(registros, 0, cantidad de registros - 1)
  retornar registros
```

La comparación usa ≤ (no <), y eso es lo que hace estable al ordenamiento: ante un empate, sale primero el elemento de la izquierda.

### 8.3 Costo

| Algoritmo | Costo |
| --- | --- |
| areaPoligono | O(v) con v = 3 o 4, es decir O(1) |
| crearRegistros | Listar las figuras, Θ(n⁴), más las áreas, Θ(f) |
| mezclar | Θ(m), con m = der − izq + 1 |
| ordenarMezcla | T(f) = 2T(f/2) + Θ(f), que por el método maestro (caso 2) da Θ(f log f) |
| figurasOrdenadasPorArea | Θ(n⁴) + Θ(f log f) |

El ordenamiento tiene el mismo costo en el mejor y en el peor caso, porque mezclar siempre recorre todos los elementos del tramo. La recurrencia sale de dividir el arreglo en dos mitades, resolver cada una y mezclar en tiempo lineal.

### 8.4 Pruebas de escritorio

**areaPoligono, v = 4, rectángulo (1,1), (5,1), (5,-2), (1,-2):**

| i | j | x\_i · y\_j − x\_j · y\_i | suma |
| --- | --- | --- | --- |
| 0 | 1 | 1·1 − 5·1 = −4 | −4 |
| 1 | 2 | 5·(−2) − 5·1 = −15 | −19 |
| 2 | 3 | 5·(−2) − 1·(−2) = −8 | −27 |
| 3 | 0 | 1·1 − 1·(−2) = 3 | −24 |

El valor absoluto es 24 y el área es 24 / 2 = 12, que coincide con 4 × 3.

**areaPoligono, v = 3, triángulo (3,2), (-4,-5), (7,-5):**

| i | j | x\_i · y\_j − x\_j · y\_i | suma |
| --- | --- | --- | --- |
| 0 | 1 | 3·(−5) − (−4)·2 = −7 | −7 |
| 1 | 2 | (−4)·(−5) − 7·(−5) = 55 | 48 |
| 2 | 0 | 7·2 − 3·(−5) = 29 | 77 |

El área es 77 / 2 = 38,5, un caso de área con medio.

**ordenarMezcla, f = 8, Lista 1.** Los registros salen en el orden R1, TA1, TR1, TR2, TR3, TR4, TR5, TR6, con áreas \[12, 14, 8, 6, 6, 6, 14, 6\].

```
[12 14 8 6 | 6 6 14 6]                       izq=0, der=7, medio=3
  [12 14 | 8 6]  →  [12][14] → [12 14]       [8][6] → [6 8]
                 →  mezclar → [6 8 12 14]    (TR2, TR1, R1, TA1)
  [6 6 | 14 6]   →  [6][6]   → [6 6]         [14][6] → [6 14]
                 →  mezclar → [6 6 6 14]     (TR3, TR4, TR6, TR5)
mezclar final: 6 (TR2) ≤ 6, sale TR2; luego los tres 6 de la derecha (TR3, TR4, TR6);
               8 (TR1); 12 (R1); 14 (TA1) ≤ 14 (TR5), sale TA1; resta TR5
```

Resultado: TR2, TR3, TR4, TR6, TR1, R1, TA1, TR5, con áreas \[6, 6, 6, 6, 8, 12, 14, 14\].

**ordenarMezcla, f = 7, Lista 3.** Los registros salen en el orden R1, C1, TA1, TR1, TR2, TR3, TR4, con áreas \[16, 16, 26, 8, 8, 8, 8\]. Aquí el tamaño es impar: medio = 3, así que la mitad izquierda tiene 4 elementos y la derecha 3.

```
[16 16 26 8 | 8 8 8]
  [16 16 | 26 8]  → [R1 C1] y [TR1 TA1]  → mezclar → [TR1 8, R1 16, C1 16, TA1 26]
  [8 8 | 8]       → [TR2 TR3] y [TR4]    → mezclar → [TR2, TR3, TR4]
mezclar final: 8 (TR1) ≤ 8 (TR2), sale TR1; después 16 > 8, salen TR2, TR3, TR4;
               luego R1, C1, TA1
```

Resultado: TR1, TR2, TR3, TR4, R1, C1, TA1, con áreas \[8, 8, 8, 8, 16, 16, 26\].

### 8.5 Resultado de la Lista 1, ordenada por área

| Id | Tipo | Área | Puntos |
| --- | --- | --- | --- |
| TR2 | Triángulo rectángulo | 6 | (1,1) (5,1) (1,-2) |
| TR3 | Triángulo rectángulo | 6 | (1,1) (5,1) (5,-2) |
| TR4 | Triángulo rectángulo | 6 | (1,1) (1,-2) (5,-2) |
| TR6 | Triángulo rectángulo | 6 | (5,1) (1,-2) (5,-2) |
| TR1 | Triángulo rectángulo | 8 | (1,1) (1,5) (5,1) |
| R1 | Rectángulo | 12 | (1,1) (5,1) (5,-2) (1,-2) |
| TA1 | Triángulo acutángulo | 14 | (1,5) (5,1) (1,-2) |
| TR5 | Triángulo rectángulo | 14 | (1,5) (1,-2) (5,-2) |

Para las otras listas, la Lista 2 tiene 25 figuras (áreas de 35 a 350), la Lista 3 tiene 7, la Lista 4 tiene 1 (TA1, de área 6) y la Lista 5 no tiene ninguna.

En la Lista 3, el mismo conjunto de cuatro puntos aparece como R1 y como C1, ambos con área 16, porque el cuadrado se cuenta también como rectángulo.

## 9. Resumen de costos

| Punto | Algoritmo | Costo |
| --- | --- | --- |
| 2 | existeRectangulo y existeCuadrado | O(1) en el mejor caso, O(n⁴) en el peor |
| 2 | existeTrianguloRectangulo y existeTrianguloAcutangulo | O(1) en el mejor caso, O(n³) en el peor |
| 3 | contarRectangulos y contarCuadrados | Θ(n⁴) |
| 3 | contarTriangulosRectangulos y contarTriangulosAcutangulos | Θ(n³) |
| 4 | dibujarPlanoYPuntos | Θ(n) |
| 5 | listarRectangulos y listarCuadrados | Θ(n⁴) |
| 5 | listarTriangulosRectangulos y listarTriangulosAcutangulos | Θ(n³) |
| 5 | dibujarFiguras | Θ(f) |
| 6 | areaPoligono | O(1) |
| 6 | ordenarMezcla | Θ(f log f) |
| 6 | figurasOrdenadasPorArea | Θ(n⁴) + Θ(f log f) |

## 10. Estructura del repositorio y ejecución

El código está en un repositorio de GitHub con esta estructura:

```
proyecto-ada/
├── README.md
├── src/
│   ├── puntos.py     (punto 1: listas de puntos)
│   ├── figuras.py    (puntos 2 y 3, y el listado de figuras del punto 5)
│   ├── dibujo.py     (puntos 4 y 5: plano, puntos y figuras con tkinter)
│   ├── areas.py      (punto 6: áreas, registros y ordenamiento)
│   └── main.py       (programa principal con el menú)
└── informe/
```

Para ejecutar el programa se necesita Python 3 con tkinter. Desde la carpeta src se corre `python main.py`. Se abre una ventana con el menú para escoger la lista de puntos y las figuras a proyectar, y un botón **Ver áreas ordenadas** que abre el listado del punto 6. Cada archivo también se puede ejecutar por separado para probar sus algoritmos (por ejemplo, `python figuras.py` imprime los resultados de los puntos 2 y 3 para las cinco listas).
