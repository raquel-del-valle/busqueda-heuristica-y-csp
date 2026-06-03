import sys
import os
from grafo import Grafo
from algoritmo import Algoritmo
#Se asume que math_utils.py tbn esta presente para las importaciones de Algoritmo

def main():
    if len(sys.argv) != 5:
        print("Uso: ./parte-2.py <vertice-1> <vertice-2> <nombre-del-mapa> <fichero-salida>", file=sys.stderr)
        sys.exit(1)

    # 1. Lectura y Validación de Argumentos
    try:
        start_node = int(sys.argv[1])
        goal_node = int(sys.argv[2])
    except ValueError:
        print("Error: Los vértices de inicio y fin deben ser números enteros.", file=sys.stderr)
        sys.exit(1)

    map_name = sys.argv[3]
    output_file = sys.argv[4]

    # 2. Cargar el Grafo
    try:
        grafo = Grafo(map_name)
    except FileNotFoundError as e:
        print(f"{e}", file=sys.stderr)
        sys.exit(1)

    # 3. Resolver el Problema
    algoritmo = Algoritmo(grafo, start_node, goal_node)
    found = algoritmo.solve()
    results = algoritmo.get_results()

    # 4. Mostrar Información en Pantalla (stdout)
    print(f"# vertices: {results['num_vertices']}")
    print(f"# arcos: {results['num_arcos']}")

    if found:
        nodes_per_sec = results['expansiones'] / results['tiempo'] if results['tiempo'] > 0 else 0

        # Formato de salida requerido
        print(f"Solución óptima encontrada con coste {results['coste_optimo']}")
        print(f"Tiempo de ejecución: {results['tiempo']:.2f} segundos")
        print(f"# expansiones: {results['expansiones']} ({nodes_per_sec:.2f} nodes/sec)")
    else:
        print("No se encontró una solución.")
        print(f"Tiempo de ejecución: {results['tiempo']:.2f} segundos")
        print(f"# expansiones: {results['expansiones']}")

    # 5. Escribir la Solución en Fichero de Salida
    if found:
        try:
            with open(output_file, 'w') as f:
                path = results['path']
                if path:
                    # Formato requerido: <inicio>-(coste)-<v1>-(coste)-<v2>...
                    f.write(f"{path[0][0]}")

                    for u, cost, v in path:
                        f.write(f"-({cost})-{v}")

                    f.write("\n")

        except IOError:
            print(f"Error al escribir en el fichero de salida: {output_file}", file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()