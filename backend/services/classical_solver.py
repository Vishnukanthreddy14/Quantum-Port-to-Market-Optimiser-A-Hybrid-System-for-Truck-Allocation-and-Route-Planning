import time
from typing import List, Dict, Any
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

def solve_cvrp_classical(
    locations: List[Dict[str, Any]],
    distance_matrix: List[List[float]],
    fleet: List[Dict[str, Any]],
    depot_index: int = 0
) -> Dict[str, Any]:
    """
    Solves Capacitated Vehicle Routing Problem (CVRP) using Google OR-Tools.
    Returns per-truck route, total distance, travel time, and cost.
    """
    start_time = time.time()
    num_vehicles = len(fleet)
    num_locations = len(locations)

    # Demands: 0 for depot, demand_kg for markets
    demands = [loc.get("demand_kg", 0) for loc in locations]
    vehicle_capacities = [truck["capacity_kg"] for truck in fleet]

    # Convert distances in km to scaled integers (e.g. meters) for OR-Tools integer solver
    scaled_distance_matrix = [
        [int(round(d * 1000)) for d in row] for row in distance_matrix
    ]

    # Create routing index manager: num_locations nodes, num_vehicles vehicles, depot_index as start and end
    manager = pywrapcp.RoutingIndexManager(
        num_locations, num_vehicles, depot_index
    )
    routing = pywrapcp.RoutingModel(manager)

    # Register distance transit callback
    def distance_callback(from_index: int, to_index: int):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return scaled_distance_matrix[from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    # Add Capacity dimension
    def demand_callback(from_index: int):
        from_node = manager.IndexToNode(from_index)
        return demands[from_node]

    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,  # null capacity slack
        vehicle_capacities,  # vehicle maximum capacities
        True,  # start cumul to zero
        "Capacity"
    )

    # Search parameters
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )
    search_parameters.time_limit.seconds = 3

    # Solve
    solution = routing.SolveWithParameters(search_parameters)

    execution_time_ms = round((time.time() - start_time) * 1000, 2)

    if not solution:
        return {
            "status": "INFEASIBLE",
            "message": "No solution found by OR-Tools satisfying constraints",
            "execution_time_ms": execution_time_ms
        }

    # Extract routes
    routes = []
    total_distance_km = 0.0
    total_cost_usd = 0.0

    for vehicle_id in range(num_vehicles):
        truck = fleet[vehicle_id]
        index = routing.Start(vehicle_id)
        route_nodes = []
        route_dist_meters = 0
        route_load_kg = 0

        while not routing.IsEnd(index):
            node_index = manager.IndexToNode(index)
            loc = locations[node_index]
            route_nodes.append({
                "location_id": loc["location_id"],
                "name": loc["name"],
                "latitude": loc["latitude"],
                "longitude": loc["longitude"],
                "demand_kg": loc["demand_kg"]
            })
            route_load_kg += loc["demand_kg"]
            previous_index = index
            index = solution.Value(routing.NextVar(index))
            route_dist_meters += routing.GetArcCostForVehicle(previous_index, index, vehicle_id)

        # Append return to depot
        depot_node = manager.IndexToNode(index)
        depot_loc = locations[depot_node]
        route_nodes.append({
            "location_id": depot_loc["location_id"],
            "name": depot_loc["name"],
            "latitude": depot_loc["latitude"],
            "longitude": depot_loc["longitude"],
            "demand_kg": 0
        })

        route_dist_km = round(route_dist_meters / 1000.0, 2)
        route_cost = round(route_dist_km * truck.get("cost_per_km_usd", 1.5), 2)
        travel_time_hours = round(route_dist_km / 30.0, 2)

        total_distance_km += route_dist_km
        total_cost_usd += route_cost

        routes.append({
            "truck_id": truck["truck_id"],
            "truck_model": truck["model"],
            "capacity_kg": truck["capacity_kg"],
            "assigned_load_kg": route_load_kg,
            "stops_count": max(0, len(route_nodes) - 2),  # excluding depot start & end
            "distance_km": route_dist_km,
            "cost_usd": route_cost,
            "estimated_time_hours": travel_time_hours,
            "route_sequence": [node["name"] for node in route_nodes],
            "route_nodes": route_nodes
        })

    total_travel_time_hours = round(total_distance_km / 30.0, 2)

    return {
        "status": "OPTIMAL",
        "solver": "Google OR-Tools (Classical Baseline)",
        "total_distance_km": round(total_distance_km, 2),
        "total_cost_usd": round(total_cost_usd, 2),
        "total_travel_time_hours": total_travel_time_hours,
        "num_vehicles_used": sum(1 for r in routes if r["stops_count"] > 0),
        "execution_time_ms": execution_time_ms,
        "routes": routes
    }

def solve_subproblem_tsp_classical(
    locations: List[Dict[str, Any]],
    distance_matrix: List[List[float]],
    truck: Dict[str, Any],
    depot_index: int = 0
) -> Dict[str, Any]:
    """
    Solves a single-truck Traveling Salesperson Problem (TSP) bundle classically using OR-Tools.
    Used for comparing quantum QAOA cluster routes with classical cluster baseline.
    """
    n = len(locations)
    if n <= 1:
        return {"status": "EMPTY", "distance_km": 0.0, "route": []}

    scaled_matrix = [
        [int(round(d * 1000)) for d in row] for row in distance_matrix
    ]

    manager = pywrapcp.RoutingIndexManager(n, 1, depot_index)
    routing = pywrapcp.RoutingModel(manager)

    def distance_callback(from_index: int, to_index: int):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return scaled_matrix[from_node][to_node]

    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)

    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )

    solution = routing.SolveWithParameters(search_parameters)
    if not solution:
        return {"status": "FAILED", "distance_km": 0.0, "route": []}

    index = routing.Start(0)
    ordered_nodes = []
    total_dist_meters = 0

    while not routing.IsEnd(index):
        node = manager.IndexToNode(index)
        ordered_nodes.append(locations[node])
        prev = index
        index = solution.Value(routing.NextVar(index))
        total_dist_meters += routing.GetArcCostForVehicle(prev, index, 0)

    # Return to depot
    ordered_nodes.append(locations[manager.IndexToNode(index)])

    dist_km = round(total_dist_meters / 1000.0, 2)
    cost_usd = round(dist_km * truck.get("cost_per_km_usd", 1.5), 2)

    return {
        "status": "OPTIMAL",
        "distance_km": dist_km,
        "cost_usd": cost_usd,
        "route_sequence": [loc["name"] for loc in ordered_nodes],
        "route_nodes": ordered_nodes
    }
