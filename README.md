# Quantum Port-to-Market Optimizer

**A Hybrid Quantum–Classical System for Truck Allocation and Route Planning**

This unified repository merges the **QubitLab React Frontend (`frontend/`)**, **FastAPI Hybrid Quantum–Classical Backend (`backend/`)**, **Streamlit Geo-Analytics Dashboard (`dashboard/`)**, and **Chennai Port Benchmark Datasets (`data/`)** with zero file collisions.

## Project Structure

```
Port to Port Backend/
├── backend/
│   ├── main.py                        # FastAPI server, Auth, Hybrid & Dynamic APIs
│   ├── test_classical.py              # Classical pipeline verification script
│   ├── schemas/models.py              # Pydantic request/response schemas
│   └── services/
│       ├── distance_service.py        # Haversine & travel-time matrix engine
│       ├── clustering_service.py      # Capacity-aware K-Means delivery bundling
│       ├── classical_solver.py        # Google OR-Tools CVRP & TSP solver
│       ├── qubo_builder.py            # QUBO matrix formulation
│       ├── quantum_solver.py          # Qiskit AerSimulator QAOA solver
│       ├── route_repair_service.py    # Bitstring decoder & feasibility repair
│       └── job_store.py               # SQLite persistence for jobs & users
├── frontend/                          # Merged React + Vite + Tailwind UI
│   ├── src/components/
│   │   ├── OptimizerDashboard.jsx     # Live Hybrid Benchmark & Geo-Route Map
│   │   ├── AuthModal.jsx              # Working Login / Signup modal
│   │   ├── DetailPage.jsx             # Existing / Quantum / Hybrid architecture pages
│   │   └── ...                        # Hero, Navigation, Workflow, Footer
│   └── package.json
├── dashboard/
│   └── app.py                         # Streamlit + Folium interactive map dashboard
├── data/
│   ├── scenario_chennai.json          # 13-location Chennai Port benchmark
│   ├── scenario_small_test.json       # 5-location quick-test scenario
│   ├── locations.csv
│   ├── fleet.csv
│   └── distance_matrix.csv
└── docs/
    └── SYSTEM_DESIGN.md               # Architecture, QUBO math, & API connections
```

## Quick Start

### 1. Start the FastAPI Backend (serves APIs + built React UI)
```bash
python3 -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```
- **Unified Web App (after `npm run build` in `frontend/`):** http://localhost:8000
- **Swagger API Docs:** http://localhost:8000/docs

### 2. Run Frontend in Dev Mode (Optional, hot-reload)
```bash
cd frontend && npm install && npm run dev
```
- **React Dev Server:** http://localhost:5173

### 3. Run Streamlit Geo-Map Dashboard (Optional)
```bash
python3 -m streamlit run dashboard/app.py --server.port 8501
```
- **Streamlit UI:** http://localhost:8501
