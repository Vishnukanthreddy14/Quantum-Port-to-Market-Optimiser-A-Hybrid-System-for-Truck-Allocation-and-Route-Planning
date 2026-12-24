from typing import List, Dict, Any

def decode_and_repair_tsp_route(
    bitstring: str,
    locations: List[Dict[str, Any]],
    distance_matrix: List[List[float]]
) -> Dict[str, Any]:
    """
    Decodes quantum sample measurement bitstring into a TSP route.
    If the quantum circuit output has missed or duplicate stops due to NISQ noise,
    this service performs greedy repair to ensure 100% feasibility.
    """
    N = len(locations)
    # Parse bitstring into time slots
    visited_slots = []
    # If bitstring length matches N*N
    if len(bitstring) == N * N:
        for t in range(N):
            step_bits = [int(bitstring[i * N + t]) for i in range(N)]
            # Find chosen stop
            chosen = [i for i, val in enumerate(step_bits) if val == 1]
            if len(chosen) == 1:
                visited_slots.append(chosen[0])
            else:
                visited_slots.append(-1)
    else:
        # Default sequential fallback
        visited_slots = list(range(N))

    # Identify missing stops
    all_stops = set(range(N))
    used_stops = [s for s in visited_slots if s in all_stops]
    seen = set()
    unique_ordered = []
    for s in used_stops:
        if s not in seen:
            unique_ordered.append(s)
            seen.add(s)

    missed = list(all_stops - seen)

    # Greedily insert missed stops at cheapest insertion point
    for m in missed:
        best_pos = len(unique_ordered)
        best_cost_delta = float('inf')
        for pos in range(1, len(unique_ordered) + 1):
            prev_idx = unique_ordered[pos - 1]
            next_idx = unique_ordered[pos % len(unique_ordered)]
            cost_delta = (distance_matrix[prev_idx][m] + 
                          distance_matrix[m][next_idx] - 
                          distance_matrix[prev_idx][next_idx])
            if cost_delta < best_cost_delta:
                best_cost_delta = cost_delta
                best_pos = pos
        unique_ordered.insert(best_pos, m)

    # Ensure depot (0) is start and end
    if 0 in unique_ordered:
        d_idx = unique_ordered.index(0)
        route_nodes = unique_ordered[d_idx:] + unique_ordered[:d_idx] + [0]
    else:
        route_nodes = [0] + unique_ordered + [0]

    # Calculate total distance
    total_dist = 0.0
    for i in range(len(route_nodes) - 1):
        u = route_nodes[i]
        v = route_nodes[i + 1]
        total_dist += distance_matrix[u][v]

    return {
        "status": "REPAIRED" if missed else "FEASIBLE",
        "missing_stops_repaired": len(missed),
        "route_indices": route_nodes,
        "total_distance_km": round(total_dist, 2),
        "route_sequence": [locations[i]["name"] for i in route_nodes]
    }
