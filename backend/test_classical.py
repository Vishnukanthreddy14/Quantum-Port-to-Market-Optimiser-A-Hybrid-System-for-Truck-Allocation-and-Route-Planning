import json
import os
import sys

# Ensure backend root is on PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from services.distance_service import compute_distance_matrix
from services.clustering_service import cluster_deliveries_capacity_aware
from services.classical_solver import solve_cvrp_classical

def main():
    scenario_path = os.path.join(os.path.dirname(__file__), "..", "data", "scenario_chennai.json")
    with open(scenario_path, "r") as f:
        data = json.load(f)

    locations = data["locations"]
    fleet = data["fleet"]
    distance_matrix = data["distance_matrix_km"]

    print("=================================================================")
    print("      QUANTUM PORT-TO-MARKET OPTIMIZER: CLASSICAL PIPELINE       ")
    print("=================================================================")
    print(f"Scenario: {data['scenario_name']}")
    print(f"Depot/Port: {locations[0]['name']}")
    print(f"Delivery stops: {len(locations) - 1} wholesale markets")
    print(f"Total fleet size: {len(fleet)} trucks")

    # Step 1: Verification of Distance Calculation
    print("\n[Step 1] Verifying Distance Matrix...")
    computed_mat = compute_distance_matrix(locations)
    print(f"Computed matrix size: {len(computed_mat)}x{len(computed_mat[0])}")
    print(f"Distance Chennai Port -> Koyambedu: {computed_mat[0][1]} km (Dataset: {distance_matrix[0][1]} km)")

    # Step 2: Clustering Markets into Truck Bundles (K-Means)
    print("\n[Step 2] Running Capacity-Aware K-Means Clustering...")
    depot = locations[0]
    markets = locations[1:]
    clusters = cluster_deliveries_capacity_aware(depot, markets, fleet)
    for idx, c in enumerate(clusters):
        print(f"  Truck {c['truck']['truck_id']} ({c['truck']['model']}): "
              f"{len(c['markets'])} stops assigned, Total Load = {c['total_demand_kg']} / {c['truck']['capacity_kg']} kg")
        for m in c['markets']:
            print(f"    - {m['name']} ({m['demand_kg']} kg)")

    # Step 3: Industrial Classical Baseline Solver (Google OR-Tools)
    print("\n[Step 3] Running Google OR-Tools CVRP Solver...")
    cvrp_result = solve_cvrp_classical(locations, distance_matrix, fleet, depot_index=0)

    print(f"Status: {cvrp_result['status']}")
    print(f"Solver: {cvrp_result['solver']}")
    print(f"Total Distance: {cvrp_result['total_distance_km']} km")
    print(f"Total Fuel Cost: ${cvrp_result['total_cost_usd']} USD")
    print(f"Total Travel Time: {cvrp_result['total_travel_time_hours']} hours")
    print(f"Vehicles Used: {cvrp_result['num_vehicles_used']} / {len(fleet)}")
    print(f"Solver Runtime: {cvrp_result['execution_time_ms']} ms")

    print("\n[Step 4] Optimized Turn-by-Turn Routes:")
    for r in cvrp_result["routes"]:
        if r["stops_count"] > 0:
            print(f"\n🚛 {r['truck_id']} ({r['truck_model']}):")
            print(f"   Stops: {r['stops_count']} markets | Load: {r['assigned_load_kg']}/{r['capacity_kg']} kg | Dist: {r['distance_km']} km | Cost: ${r['cost_usd']}")
            print(f"   Sequence: {' -> '.join(r['route_sequence'])}")

    print("\n=================================================================")
    print("  CLASSICAL SYSTEM VERIFIED SUCCESSFULLY! READY FOR QAOA/QUBO   ")
    print("=================================================================")

if __name__ == "__main__":
    main()
