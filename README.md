# Plano cartesiano y figuras geométricas

Proyecto de **Análisis y Diseño de Algoritmos I** (Universidad del Valle).
Profesor: Julián Andrés Rodas Laverde.
Autor: Bryan Steven Ospina.

## ¿Qué hace?

Herramienta para un profesor de matemáticas de séptimo grado. A partir de listas de puntos en el plano cartesiano, el programa:

- determina si se pueden formar un **rectángulo**, un **cuadrado**, un **triángulo acutángulo** y un **triángulo rectángulo**;
- cuenta cuántas figuras de cada tipo se pueden formar;
- dibuja el plano, los puntos y las figuras que el usuario escoja en un menú;
- calcula el **área** de cada figura, la guarda con su identificador y los puntos que la forman, y las ordena de menor a mayor área.

Todos los algoritmos están programados a mano: no se usan librerías que reemplacen el análisis algorítmico. `tkinter` se usa solo para dibujar.

## Requisitos

- Python 3 con `tkinter` (viene incluido en el instalador de python.org para Windows y Mac).

## Cómo ejecutarlo

Desde la carpeta del proyecto:

```
py main.py
```

(En Linux o Mac: `python3 main.py`). Se abre una ventana donde se escoge la lista de puntos y las figuras a proyectar. El botón **Ver áreas ordenadas** muestra el listado del punto 6.

También se pueden probar los algoritmos por separado en la terminal:

```
py figuras.py    # existencia y conteo de figuras en las 5 listas
py areas.py      # áreas y orden de las figuras en las 5 listas
```

## Archivos

| Archivo | Contenido | Punto del enunciado |
|---|---|---|
| `puntos.py` | Las 5 listas de puntos de prueba | 1 |
| `figuras.py` | Existencia, conteo y listado de figuras | 2, 3 y 5 |
| `dibujo.py` | Plano cartesiano, puntos y figuras con tkinter | 4 y 5 |
| `areas.py` | Área, registro de figuras y merge sort | 6 |
| `main.py` | Programa principal con el menú | 5 y 6 |

El informe con el pseudocódigo, las pruebas de escritorio y el costo de cada algoritmo está en este repositorio.

## Ideas principales

- Solo se usan **enteros**: los ángulos se verifican con el producto punto y las longitudes con distancias al cuadrado, sin raíces ni decimales.
- Rectángulo: cuatro ángulos rectos. Cuadrado: rectángulo con dos lados consecutivos iguales.
- Triángulo rectángulo: algún ángulo recto. Triángulo acutángulo: los tres ángulos agudos.
- Área con la fórmula del topógrafo (shoelace).
- Ordenamiento: merge sort propio, estable.

## Costos

| Algoritmo | Costo |
|---|---|
| Existencia de rectángulo y cuadrado | O(1) mejor caso, O(n⁴) peor caso |
| Existencia de triángulos | O(1) mejor caso, O(n³) peor caso |
| Conteo y listado con rectángulos o cuadrados | Θ(n⁴) |
| Conteo y listado de triángulos | Θ(n³) |
| Dibujo del plano y los puntos | Θ(n) |
| Ordenamiento por área (f figuras) | Θ(f log f) |
