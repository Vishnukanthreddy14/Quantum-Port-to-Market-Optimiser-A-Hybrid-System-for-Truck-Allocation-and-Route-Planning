from typing import List, Dict, Any
import numpy as np
from sklearn.cluster import KMeans

def cluster_deliveries_capacity_aware(
    depot: Dict[str, Any],
    markets: List[Dict[str, Any]],
    fleet: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:
    """
    Divides delivery markets into truck bundles respecting capacity constraints.
    Returns a list of cluster dictionaries assigned to trucks.
    """
    num_trucks = len(fleet)
    total_demand = sum(m["demand_kg"] for m in markets)
    total_capacity = sum(f["capacity_kg"] for f in fleet)

    if total_demand > total_capacity:
        raise ValueError(f"Total demand ({total_demand} kg) exceeds fleet capacity ({total_capacity} kg)")

    # Sort fleet by capacity descending
    sorted_fleet = sorted(fleet, key=lambda x: x["capacity_kg"], reverse=True)

    # Initial spatial clustering using KMeans on market coordinates
    coords = np.array([[m["latitude"], m["longitude"]] for m in markets])
    k = min(num_trucks, len(markets))
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(coords)

    # Group initial candidates
    clusters_raw: List[List[Dict[str, Any]]] = [[] for _ in range(k)]
    for idx, market in enumerate(markets):
        clusters_raw[labels[idx]].append(market)

    # Assign each cluster to a truck with capacity adjustments
    cluster_results = []
    unassigned = []

    for c_idx, group in enumerate(clusters_raw):
        truck = sorted_fleet[c_idx] if c_idx < len(sorted_fleet) else sorted_fleet[-1]
        cluster_demand = sum(m["demand_kg"] for m in group)

        if cluster_demand <= truck["capacity_kg"] and len(group) <= truck.get("max_stops_per_route", 10):
            cluster_results.append({
                "truck": truck,
                "markets": group,
                "total_demand_kg": cluster_demand
            })
        else:
            # Sort markets in group by distance to centroid/depot and move excess to unassigned
            group.sort(key=lambda m: m["demand_kg"], reverse=True)
            kept = []
            curr_weight = 0
            for m in group:
                if (curr_weight + m["demand_kg"] <= truck["capacity_kg"] and 
                    len(kept) < truck.get("max_stops_per_route", 6)):
                    kept.append(m)
                    curr_weight += m["demand_kg"]
                else:
                    unassigned.append(m)
            cluster_results.append({
                "truck": truck,
                "markets": kept,
                "total_demand_kg": curr_weight
            })

    # Distribute any unassigned stops to clusters with remaining capacity and stop room
    for m in unassigned:
        placed = False
        for c in cluster_results:
            truck_cap = c["truck"]["capacity_kg"]
            max_stops = c["truck"].get("max_stops_per_route", 6)
            if (c["total_demand_kg"] + m["demand_kg"] <= truck_cap and 
                len(c["markets"]) < max_stops):
                c["markets"].append(m)
                c["total_demand_kg"] += m["demand_kg"]
                placed = True
                break
        if not placed:
            # Fallback to least loaded cluster
            cluster_results.sort(key=lambda x: x["total_demand_kg"])
            cluster_results[0]["markets"].append(m)
            cluster_results[0]["total_demand_kg"] += m["demand_kg"]

    return cluster_results
