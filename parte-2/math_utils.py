import math

#Radio de la Tierra en metros (aproxiado)
R_EARTH = 6371000

def haversine_distance(coord1, coord2):
    """Calcula la distancia ortodrómica (Great-Circle Distance) en metros
    entre dos coordenadas (latitud, longitud) en grados"""
    lat1, lon1 = coord1
    lat2, lon2 = coord2

    #Convertir grados a radianes
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    delta_phi = math.radians(lat2 - lat1)
    delta_lambda = math.radians(lon2 - lon1)

    #Formula de Haversine
    a = math.sin(delta_phi / 2)**2 + math.cos(phi1) * math.cos(phi2) * math.sin(delta_lambda / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distance = R_EARTH * c
    return distance
