import time
from abierta import Abierta
from cerrada import Cerrada
from math_utils import haversine_distance

class Algoritmo:
    """Clase que implementa el algoritmo A* para la búsqueda del camino óptimo"""

    def __init__(self, grafo_instance, start_node, goal_node):
        self.grafo = grafo_instance
        self.start = start_node
        self.goal = goal_node
        self.expansions = 0
        self.path = []
        self.total_cost = -1
        self.time_taken = 0.0

        # g_score: Coste acumulado real (g(n))
        self.g_score = {node: float('inf') for node in self.grafo.coords}
        # parent: Punteros de padre {hijo: (padre, coste_del_arco)}
        self.parent = {}

    def _heuristic(self, node_id):
        """Calcula h(n): Distancia ortodrómica desde node_id hasta el objetivo"""
        if node_id not in self.grafo.coords or self.goal not in self.grafo.coords:
            return 0

        coord_n = self.grafo.coords[node_id]
        coord_goal = self.grafo.coords[self.goal]
        return haversine_distance(coord_n, coord_goal)

    def solve(self):
        """Ejecuta el algoritmo A*"""

        open_list = Abierta()
        closed_list = Cerrada()

        # Inicialización
        self.g_score[self.start] = 0
        h_start = self._heuristic(self.start)
        f_start = self.g_score[self.start] + h_start

        open_list.insert(f_start, self.start)

        start_time = time.time()

        while not open_list.is_empty():
            u = open_list.pop()

            if u is None: break

            #Ya fue expandido, ignorar
            if closed_list.contains(u):
                continue

            closed_list.insert(u)
            self.expansions += 1

            #Condición de parada (optima garantizada por A*)
            if u == self.goal:
                self.time_taken = time.time() - start_time
                self._reconstruct_path()
                return True

            #Recorrer vecinos (Relajación)
            if u in self.grafo.adj:
                for v, cost_uv in self.grafo.adj[u]:
                    tentative_g_score = self.g_score[u] + cost_uv
                    if tentative_g_score < self.g_score.get(v, float('inf')):
                        self.g_score[v] = tentative_g_score
                        self.parent[v] = (u, cost_uv)

                        h_v = self._heuristic(v)
                        f_v = self.g_score[v] + h_v
                        open_list.insert(f_v, v)

        self.time_taken = time.time() - start_time
        return False

    def _reconstruct_path(self):
        """Reconstruye el camino y establece el coste total."""
        current = self.goal
        path_segments = []
        self.total_cost = self.g_score.get(self.goal, -1)

        if self.total_cost == -1: return

        while current != self.start:
            parent_node, cost = self.parent[current]
            path_segments.append((parent_node, cost, current))
            current = parent_node

        self.path = path_segments[::-1]

    def get_results(self):
        """Devuelve los resultados en el formato requerido."""
        return {
            "num_vertices": self.grafo.num_vertices,
            "num_arcos": self.grafo.num_arcos,
            "solucion_encontrada": self.total_cost != -1,
            "coste_optimo": self.total_cost,
            "tiempo": self.time_taken,
            "expansiones": self.expansions,
            "path": self.path
        }
