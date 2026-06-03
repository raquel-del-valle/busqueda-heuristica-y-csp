class Abierta:
    """
    Implementación de la Lista Abierta usando Cestos de Dial (Buckets).
    Permite inserción y extracción en tiempo constante O(1).
    """
    
    def __init__(self):
        # Diccionario de cestos: {coste_f: [lista_de_nodos]}
        self.buckets = {}
        # Diccionario para ocntrol de duplicados y seguimiento de costes actuales
        self.entries = {} #{node_id: f_score}
        # Guardamos coste min actual para no empezar a buscar desde 0 en cada pop
        self.min_f = float('inf')
        self.num_elementos = 0

    def insert(self, f_score, node_id):
        """Inserta o actualiza un nodo pen su cesto correspondiente"""
        # Convertimos a int ya que Dial requiere índices discretos (buckets)
        f_score = int(f_score)
        # Si nodo ya existe y nuevo coste no es mejor -> ignoramos
        if node_id in self.entries:
            if f_score >= self.entries[node_id]:  
                return
            # Si coste mejor -> eliminamos entrada antigua del cesto
            old_f = self.entries[node_id]
            self.buckets[old_f].remove(node_id)
            self.num_elementos -= 1
        # Insertar en el nuevo cesto
        if f_score not in self.buckets:
            self.buckets[f_score] = []

        self.buckets[f_score].append(node_id)
        self.entries[node_id] = f_score
        self.num_elementos += 1
        # Actualizamos el puntero al coste mín
        if f_score < self.min_f:
            self.min_f = f_score

    def pop(self):
        """Extrae un nodo del cesto con el menor f_score"""
        if self.is_empty():
            return None
        # Buscamos el primer cesto no vacío empezando desde mín conocido
        while self.min_f not in self.buckets or not self.buckets[self.min_f]:
            self.min_f += 1
        # Extraemos el nodo 
        node_id = self.buckets[self.min_f].pop()
        del self.entries[node_id]
        self.num_elementos -= 1
        return node_id

    def is_empty(self):
        """Comprueba si la cola está vacía."""
        # Comprueba si la lista abierta está vacía
        return self.num_elementos == 0
