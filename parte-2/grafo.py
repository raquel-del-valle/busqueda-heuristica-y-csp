import sys
import os

class Grafo:
    """Clase para representar y cargar el grafo y sus coordenadas"""
    def __init__(self, map_name):
        self.map_name = map_name
        self.num_vertices = 0
        self.num_arcos = 0
        self.adj = {} # Lista de adyacencia: {u: [(v, cost), ...]}
        self.coords = {} # Coordenadas: {id: (lat, lon)}
        self._load_graph()

    def _load_graph(self):
        """Carga los ficheros .gr y .co."""

        # 1. Cargar Coordenadas (.co) [cite: 95, 96]
        coord_file = f"{self.map_name}.co"
        try:
            with open(coord_file, 'r') as f:
                for line in f:
                    if line.startswith('v'):
                        parts = line.strip().split()
                        node_id = int(parts[1])
                        # El formato es <longitud> <latitud> * 10^6
                        lat = int(parts[3]) / 1000000.0
                        lon = int(parts[2]) / 1000000.0
                        self.coords[node_id] = (lat, lon)
                        self.num_vertices += 1
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: Fichero de coordenadas no encontrado: {coord_file}")
        
        # 2. Cargar Grafo (.gr)
        graph_file = f"{self.map_name}.gr"
        try:
            with open(graph_file, 'r') as f:
                for line in f:
                    if line.startswith('a'):
                        parts = line.strip().split()
                        u = int(parts[1])
                        v = int(parts[2])
                        cost = int(parts[3])  # Distancia en metros
                        if u not in self.adj:
                            self.adj[u] = []
                        self.adj[u].append((v, cost))
                        self.num_arcos += 1
        except FileNotFoundError:
            raise FileNotFoundError(f"Error: Fichero de grafo no encontrado: {graph_file}")

