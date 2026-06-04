# Inteligencia Artificial: Búsqueda Heurística y Satisfacción de Restricciones

Proyecto desarrollado en pareja para la asignatura de Heurística y Optimización (3º curso del Grado en Ingeniería Informática en la UC3M).

Consiste en el diseño e implementación de modelos de Inteligencia Artificial para abordar dos problemas de alta complejidad computacional: un problema de asignación lógica y un problema de optimización de rutas en redes viales masivas.

## Parte 1: Satisfacción de Restricciones (BINAIRO)
Modelización y resolución del pasatiempo BINAIRO sobre una rejilla cuadrangular utilizando el paradigma CSP (Constraint Satisfaction Problem) con la librería `python-constraint`.

*   **Modelado del Espacio:** El problema se formaliza utilizando $n^2$ variables discretas con un dominio binario de $\{0,1\}$.
*   **Restricciones de Equilibrio:** Se implementan restricciones para garantizar matemáticamente que el sumatorio de cada fila y columna sea exactamente $\frac{n}{2}$.
*   **Restricciones de Adyacencia:** Se aplican restricciones en grupos de 3 celdas consecutivas para evitar más de dos discos del mismo color adyacentes. Esto genera un total de $2n^2 - 4n$ restricciones lógicas.
*   **Análisis de Rendimiento:** La complejidad teórica crece exponencialmente con el número de celdas vacías. Se determina que la viabilidad del algoritmo en instancias grandes ($12\times12$ o superiores) depende críticamente de la cantidad de pistas iniciales para permitir una propagación temprana y eficiente y evitar el *backtracking* masivo.

## Parte 2: Búsqueda Heurística (A*)
Implementación desde cero del algoritmo A* para calcular el camino más corto entre dos puntos geográficos en los mapas de la *9th DIMACS Shortest-Path Challenge*.

*   **Heurística Informada y Admisible:** Se utiliza la fórmula de Haversine para estimar el coste mediante la distancia ortodrómica mínima (en línea recta sobre una esfera). Esto garantiza la optimalidad del camino ya que la estimación nunca sobreestima el coste real de las carreteras (h(n) ≤ h*(n)).
*   **Frontera de Búsqueda de Baja Latencia:** La "Lista Abierta" se ha implementado mediante una estructura de *Cestos de Dial (Buckets)*. Esta decisión arquitectónica permite realizar operaciones de inserción y extracción del nodo más prometedor con una complejidad de tiempo constante $\mathcal{O}(1)$.
*   **Gestión de Estados (Lista Cerrada):** Para garantizar la completitud y evitar bucles en grafos cíclicos, se utiliza una tabla Hash (diccionarios en Python) que registra los nodos expandidos con una complejidad de acceso $\mathcal{O}(1)$.
*   **Comparativa de Rendimiento:** Las pruebas empíricas demuestran que, frente a un algoritmo de fuerza bruta (Dijkstra ciego), la heurística elegida reduce drásticamente el número de expansiones requeridas en el grafo, alcanzando diferencias de más de 70.000 nodos evitados en rutas largas.

## Despliegue y Ejecución
El proyecto está dividido en dos módulos independientes.

**Ejecución de BINAIRO (CSP):**
El script recibe el fichero de entrada con la instancia inicial y la resuelve:
```bash
python3 parte-1/parte-1.py casos/test1.in solucion.out
```
**Ejecución de Búsqueda de Rutas (A):**
Requiere los identificadores de origen y destino, la ruta base del mapa (.gr y .co) y el fichero de salida:
```bash
python3 parte-2/parte-2.py 1 309 USA-road-d.BAY solucion.txt
```

## Documentación Técnica
Para profundizar en el diseño de los algoritmos, la justificación del modelado matemático y el análisis exhaustivo de la complejidad y tiempos de ejecución, puedes consultar la [Memoria Técnica del Proyecto](./memoria.pdf).
