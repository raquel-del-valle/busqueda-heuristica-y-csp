class Cerrada:
    """Implementación de la Lista Cerrada para almacenar los nodos que han sido expandidos (procesados)"""
    def __init__(self):
        self.expanded = set()

    def insert(self, node_id):
        """Añade un nodo expandido"""
        self.expanded.add(node_id)

    def contains(self, node_id):
        """Verifica si un nodo ya ha sido expandido"""
        return node_id in self.expanded
