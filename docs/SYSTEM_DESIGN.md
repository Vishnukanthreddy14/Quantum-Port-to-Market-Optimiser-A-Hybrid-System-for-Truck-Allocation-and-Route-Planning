# System Design — Quantum Port-to-Market Optimizer

## 1. High-Level Architecture

The **Quantum Port-to-Market Optimizer** is a unified **Hybrid Quantum–Classical** logistics platform combining:
1. **React + Tailwind Web Application (`frontend/`)**: QubitLab landing experience, authentication, research documentation, and an interactive Hybrid Optimizer Workbench with live geo-route visualization.
2. **FastAPI Backend (`backend/`)**: REST API orchestrating distance computation, K-Means clustering, Google OR-Tools CVRP, Qiskit Aer QAOA quantum optimization, feasibility repair, and SQLite job persistence.
3. **Streamlit Geo-Analytics Dashboard (`dashboard/`)**: Interactive Folium/Leaflet map workbench for multi-vehicle route inspection.

```
┌──────────────────────────────────────────────────────────────────────┐
│                        USER INTERFACE LAYER                          │
│  React Web App (frontend/, port 5173 or served via FastAPI /dist)    │
│  Streamlit Folium Dashboard (dashboard/app.py, port 8501)            │
└───────────────────────────────┬──────────────────────────────────────┘
                                │ HTTP / REST JSON (/api/*)
┌───────────────────────────────▼──────────────────────────────────────┐
│                      FASTAPI BACKEND (backend/main.py)               │
│  • Auth & Users (/api/auth/signup, /api/auth/login)                  │
│  • Scenarios (/api/scenarios, /api/scenario/{id})                    │
│  • Distance & Travel-Time Service (services/distance_service.py)     │
│  • Capacity-Aware K-Means Clustering (services/clustering_service.py)│
│  • Classical Baseline Solver: Google OR-Tools (classical_solver.py)  │
│  • QUBO & Ising Hamiltonian Builder (qubo_builder.py)                │
│  • Quantum Solver: Qiskit AerSimulator QAOA (quantum_solver.py)      │
│  • Route Decoder & Feasibility Repair (route_repair_service.py)      │
│  • Dynamic Re-Optimization (/api/optimize/reoptimize)                │
│  • Result & Job Store (SQLite: data/jobs.db via job_store.py)        │
└──────────────────────────────────────────────────────────────────────┘
```

---

## 2. Hybrid Quantum–Classical Pipeline

1. **Input & Validation**: Port depot, market GPS coordinates, demands (kg), and truck capacities (kg) are validated.
2. **Distance & Travel-Time Matrix**: Symmetric Haversine great-circle distances (or precomputed road matrix) and urban travel times (30 km/h baseline).
3. **Capacity-Aware K-Means Clustering**: Markets are grouped into truck-sized bundles (3–5 stops) so each subproblem fits within NISQ qubit limits.
4. **Classical Baseline (Google OR-Tools)**: Solves the full CVRP using `PATH_CHEAPEST_ARC` + `GUIDED_LOCAL_SEARCH` to produce a 100% optimal reference.
5. **QUBO Formulation & QAOA (Qiskit AerSimulator)**:
   - Depot is fixed at step `t = 0`, reducing binary variables from `N²` to `(N-1)²`.
   - QUBO is mapped to an Ising Hamiltonian `(J_zz, h_z)`.
   - Parameterized QAOA circuits (`p = 1` or `2` layers) are tuned with `COBYLA` over `AerSimulator` shots.
6. **Route Decoder & Feasibility Repair**: Noisy bitstrings are decoded, duplicates removed, and any skipped stops are inserted at minimum-detour positions (`0` constraint violations guaranteed).
7. **Benchmark & Persistence**: Classical vs Quantum distance, fuel cost, optimality gap %, qubit count, circuit depth, and gate counts are stored in `data/jobs.db`.

---

## 3. Required & Optional External APIs / Connections

| Integration | Status | Required? | Purpose & How to Connect |
| :--- | :--- | :--- | :--- |
| **Local Python & Qiskit AerSimulator** | **Active (Built-in)** | Yes (already installed) | Runs QAOA quantum circuits locally with zero external API keys needed. |
| **Google OR-Tools** | **Active (Built-in)** | Yes (already installed) | Runs industrial CVRP classical baseline locally. |
| **SQLite (`data/jobs.db`)** | **Active (Built-in)** | Yes (auto-created) | Stores user accounts and optimization job history. |
| **OpenStreetMap / OSRM Public API** | Optional upgrade | No (Haversine + Chennai road matrix built-in) | For live turn-by-turn road geometry outside Chennai, call `https://router.project-osrm.org/table/v1/driving/...` (free, no key needed). |
| **Google Maps Distance Matrix API** | Optional upgrade | No | For live real-time traffic ETAs in production, set `GOOGLE_MAPS_API_KEY`. |
| **IBM Quantum Runtime** | Optional upgrade | No (`AerSimulator` runs locally) | To run QAOA on real IBM QPU hardware instead of local simulator, install `qiskit-ibm-runtime` and set `QISKIT_IBM_TOKEN`. |

---

## 4. API Reference (`backend/main.py`)

- `GET /api/health` — Backend health & active solver modules
- `POST /api/auth/signup` / `POST /api/auth/login` — User authentication
- `GET /api/scenarios` & `GET /api/scenario/{id}` — Load `chennai` (13 stops) or `small_test` (5 stops)
- `POST /api/distance/matrix` — Compute pairwise distance & travel time matrices
- `POST /api/cluster/workload` — Run capacity-aware K-Means clustering
- `POST /api/optimize/classical` — Run Google OR-Tools CVRP solver
- `POST /api/optimize/quantum` — Run K-Means + QAOA + Route Repair
- `POST /api/optimize/hybrid-compare` — Run Classical & Quantum side-by-side benchmark
- `POST /api/optimize/reoptimize` — Dynamic traffic / blocked-stop / new-stop re-optimization
- `GET /api/jobs` & `GET /api/jobs/{job_id}` — Query persisted optimization runs
