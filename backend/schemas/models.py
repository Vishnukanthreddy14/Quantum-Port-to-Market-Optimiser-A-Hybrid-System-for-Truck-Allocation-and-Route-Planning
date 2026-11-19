from pydantic import BaseModel
from typing import List, Optional, Dict, Any


class Location(BaseModel):
    location_id: str
    name: str
    type: str  # 'port' or 'market'
    latitude: float
    longitude: float
    demand_kg: int = 0


class Truck(BaseModel):
    truck_id: str
    model: str
    capacity_kg: int
    cost_per_km_usd: float = 1.5
    max_stops_per_route: int = 6


class OptimizeRequest(BaseModel):
    scenario_name: Optional[str] = "Custom Scenario"
    locations: List[Location]
    fleet: List[Truck]
    distance_matrix_km: Optional[List[List[float]]] = None
    p_layers: int = 1
    shots: int = 512


class ReoptimizeRequest(BaseModel):
    scenario_name: Optional[str] = "Dynamic Re-Optimization"
    locations: List[Location]
    fleet: List[Truck]
    traffic_factor: float = 1.0
    blocked_location_ids: Optional[List[str]] = None
    new_stops: Optional[List[Location]] = None
    p_layers: int = 1
    shots: int = 512


class TruckRoute(BaseModel):
    truck_id: str
    truck_model: str
    capacity_kg: int
    assigned_load_kg: int
    stops_count: int
    distance_km: float
    cost_usd: float
    estimated_time_hours: float
    route_sequence: List[str]
    route_nodes: List[Dict[str, Any]]
    quantum_stats: Optional[Dict[str, Any]] = None


class OptimizeResponse(BaseModel):
    job_id: Optional[str] = None
    scenario_name: str
    status: str
    solver: str
    total_distance_km: float
    total_cost_usd: float
    total_travel_time_hours: float
    num_vehicles_used: int
    execution_time_ms: float
    routes: List[TruckRoute]
    clustering_summary: Optional[List[Dict[str, Any]]] = None


class SignupRequest(BaseModel):
    name: str
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str
