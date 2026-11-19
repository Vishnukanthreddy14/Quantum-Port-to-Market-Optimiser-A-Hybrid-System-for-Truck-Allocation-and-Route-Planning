import math
from typing import List, Dict, Any, Tuple
import numpy as np

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great-circle distance between two points on the Earth's surface (in km).
    """
    R = 6371.0  # Earth's radius in kilometers
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2.0) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(dlon / 2.0) ** 2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1.0 - a))
    return round(R * c, 2)

def compute_distance_matrix(locations: List[Dict[str, Any]]) -> List[List[float]]:
    """
    Computes a symmetric distance matrix in km for a list of locations.
    Each location dict must have 'latitude' and 'longitude'.
    """
    n = len(locations)
    matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            dist = haversine_distance(
                locations[i]["latitude"], locations[i]["longitude"],
                locations[j]["latitude"], locations[j]["longitude"]
            )
            matrix[i][j] = dist
            matrix[j][i] = dist
    return matrix

def compute_travel_time_matrix(distance_matrix: List[List[float]], avg_speed_kmh: float = 30.0) -> List[List[float]]:
    """
    Computes travel time matrix in hours given distance matrix and average city speed.
    """
    n = len(distance_matrix)
    time_matrix = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j:
                time_matrix[i][j] = round(distance_matrix[i][j] / avg_speed_kmh, 3)
    return time_matrix
