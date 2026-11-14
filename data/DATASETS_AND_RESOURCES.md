# Quantum Port-to-Market Optimizer: Datasets & Resources Guide

This document provides a comprehensive guide to the datasets, data schema, benchmark resources, real-world data sources, and synthetic data generators prepared for the **Quantum Port-to-Market Optimizer** (Hybrid QAOA + OR-Tools VRP/TSP).

---

## 1. Project Data Requirements & Schema

The system requires four synchronized data entities matching the architectural pipeline:

```
[Port / Depot Coordinates]  +  [Market Demands & Coordinates]
               │                              │
               └──────────────┬───────────────┘
                              ▼
                   [Distance Matrix (km)]
                              │
                    [Fleet Capabilities]
                              ▼
       [K-Means Clustering -> QUBO Builder -> QAOA / OR-Tools]
```

### Table 1: Entity Schemas

#### A. Locations (`locations.csv`)
| Column | Type | Unit / Format | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `location_id` | String | `DEPOT-00` / `MKT-xx` | Unique identifier. `DEPOT-00` is reserved for port/warehouse. | `DEPOT-00` |
| `name` | String | Text | Human-readable name of port or market | `Chennai Port (Depot)` |
| `type` | String | `port` or `market` | Distinguishes starting/returning depot from delivery nodes | `port` |
| `latitude` | Float | Decimal degrees | WGS84 GPS latitude | `13.0844` |
| `longitude`| Float | Decimal degrees | WGS84 GPS longitude | `80.2941` |
| `demand_kg`| Integer / Float | Kilograms (kg) | Delivery weight required (0 for port/depot) | `1400` |

#### B. Fleet (`fleet.csv`)
| Column | Type | Unit / Format | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `truck_id` | String | `TRK-xx` | Unique vehicle code | `TRK-01` |
| `model` | String | Text | Vehicle chassis/cooling classification | `Eicher Pro 2049 (4T Reefer)` |
| `capacity_kg` | Float | Kilograms (kg) | Maximum allowable payload | `4000` |
| `cost_per_km_usd` | Float | USD / km | Operating cost rate | `1.60` |
| `max_stops_per_route` | Integer | Integer | Recommended cluster size (usually 3 to 6 stops) | `6` |

#### C. Distance Matrix (`distance_matrix.csv`)
- Square symmetric matrix ($N \times N$) of road or great-circle distances in **kilometers**.
- Diagonals are `0.0`.
- Computed via **Haversine formula** (geometric geodesic) or **OpenStreetMap / OSRM API** (actual road travel).

---

## 2. Prepared Project Datasets (In Workspace)

The following datasets have been formatted, validated, and placed in the project repository:

### 1. Real-World Logistics (`data/real_world/`)
- **[chennai_real_locations.csv](file:///Users/vishnukanthreddy/Documents/antigravity/Quantum%20Port%20to%20Market%20Optimiser/data/real_world/chennai_real_locations.csv)**: 12 landmark wholesale markets across Chennai connected to Chennai Port (e.g., Koyambedu Wholesale Complex, Kasimedu Fishery Harbour, George Town Bazaar, Tambaram Yard, Madhavaram Perishables).
- **[chennai_real_fleet.csv](file:///Users/vishnukanthreddy/Documents/antigravity/Quantum%20Port%20to%20Market%20Optimiser/data/real_world/chennai_real_fleet.csv)**: 3-truck commercial fleet (Tata 407, Eicher Pro Reefer, Mahindra Furio).
- **[chennai_real_distance_matrix.csv](file:///Users/vishnukanthreddy/Documents/antigravity/Quantum%20Port%20to%20Market%20Optimiser/data/real_world/chennai_real_distance_matrix.csv)**: Accurate pairwise km matrix.
- **[chennai_real_bundle.json](file:///Users/vishnukanthreddy/Documents/antigravity/Quantum%20Port%20to%20Market%20Optimiser/data/real_world/chennai_real_bundle.json)**: Ready-to-load JSON package for Streamlit or FastAPI backends.

### 2. Synthetic Benchmark Datasets (`data/synthetic/`)
Tailored for hybrid QAOA and OR-Tools scaling tests:

| Folder | Stops | Trucks | Purpose |
| :--- | :--- | :--- | :--- |
| **`small_qaoa_4`** | 4 markets + 1 port | 1 truck | **Pure Quantum Verification**: Small enough to map directly to standard local Qiskit Aer statevectors (4-8 qubits for sub-permutations). |
| **`benchmark_8`** | 8 markets + 1 port | 2 trucks | **2-Cluster Hybrid Test**: Tests K-means dividing 8 stops into 2 groups of 4, solved via parallel QAOA circuits. |
| **`hybrid_16`** | 16 markets + 1 port | 3 trucks | **Standard Operational Profile**: Real-world scale matching the abstract's 3-6 stops per truck. |
| **`max_test_20`** | 20 markets + 1 port | 4 trucks | **Maximum Abstract Stress Test**: Tests boundary conditions of fleet capacity and classical vs quantum benchmark timings. |

---

## 3. Public Resources for Real-World Data & Benchmarks

When extending beyond Chennai or testing global standard instances, use these authoritative resources:

### A. Operations Research & VRP Standard Benchmarks
1. **CVRPLIB (Capacitated Vehicle Routing Problem Library)**
   - *URL*: [http://vrp.atd-lab.inf.puc-rio.br/index.php/en/](http://vrp.atd-lab.inf.puc-rio.br/index.php/en/)
   - *Details*: The gold-standard library for VRP/CVRP (Augerat sets A, B, P; Christofides instances). Contains node coordinates, depot, and customer demands with known mathematically optimal values.
2. **TSPLIB (Traveling Salesperson Problem Library)**
   - *URL*: [http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/](http://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/)
   - *Details*: Canonical TSP distance matrices and geographic instances (e.g., `eil51`, `berlin52`). Ideal for benchmarking individual QAOA cluster routes.

### B. Real-World Geographic & Road Network APIs
1. **OpenStreetMap (OSM) & Overpass Turbo**
   - *URL*: [https://overpass-turbo.eu/](https://overpass-turbo.eu/)
   - *Use*: Query real commercial logistics nodes:
     ```overpass
     [out:json];
     node["amenity"="marketplace"](around:25000, 13.0827, 80.2707);
     out;
     ```
2. **OSRM (Open Source Routing Machine)**
   - *URL*: [http://project-osrm.org/](http://project-osrm.org/) (Demo: `http://router.project-osrm.org/table/v1/driving/...`)
   - *Use*: Returns exact road driving distance and driving duration matrices instead of straight-line Haversine math.
3. **Data.gov.in (Open Government Data India)**
   - *URL*: [https://data.gov.in/](https://data.gov.in/)
   - *Use*: Search "Agmarknet Wholesale Markets" for official agricultural market locations, daily arrivals, and tonnage demands.

---

## 4. Synthetic Data Generation Tooling

If you need to generate any custom scenario with any number of stops, city centers, or vehicle types on the fly:

Run the script located at [`scripts/generate_synthetic_data.py`](file:///Users/vishnukanthreddy/Documents/antigravity/Quantum%20Port%20to%20Market%20Optimiser/scripts/generate_synthetic_data.py):

```bash
python3 scripts/generate_synthetic_data.py
```

### Modifying the Generator for Any City:
Simply call `generate_synthetic_scenario(name, center_lat, center_lon, num_markets, radius_km, seed)` in the script. It automatically computes:
1. Polar-distributed realistic urban market coordinates.
2. Random, realistic demand distributions ($250\text{ kg} - 1500\text{ kg}$).
3. Matching fleet specifications with capacity headroom check.
4. Pairwise Haversine distance matrix.
5. Exports both CSVs and JSON bundle.
