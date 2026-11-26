import os
import sys
import json
import time
import hashlib
import secrets
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from typing import Dict, Any, List

# Ensure backend root is importable regardless of working directory
BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from schemas.models import (
    OptimizeRequest,
    ReoptimizeRequest,
    OptimizeResponse,
    Location,
    SignupRequest,
    LoginRequest,
)
from services.distance_service import compute_distance_matrix, compute_travel_time_matrix
from services.clustering_service import cluster_deliveries_capacity_aware
from services.classical_solver import solve_cvrp_classical
from services.quantum_solver import solve_subproblem_qaoa
from services.job_store import save_job, list_jobs, get_job, create_user, get_user_by_email

app = FastAPI(
    title="Quantum Port-to-Market Optimizer Backend",
    description="Hybrid Quantum-Classical System for Truck Allocation & Route Planning (OR-Tools + K-Means + Qiskit QAOA)",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PROJECT_ROOT = os.path.abspath(os.path.join(BACKEND_DIR, ".."))
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
FRONTEND_DIST_DIR = os.path.join(PROJECT_ROOT, "frontend", "dist")


def _hash_password(password: str, salt: str = "") -> str:
    if not salt:
        salt = secrets.token_hex(8)
    digest = hashlib.sha256(f"{salt}:{password}".encode("utf-8")).hexdigest()
    return f"{salt}${digest}"


def _verify_password(password: str, stored_hash: str) -> bool:
    if "$" not in stored_hash:
        return False
    salt, _ = stored_hash.split("$", 1)
    return _hash_password(password, salt) == stored_hash


@app.get("/api/health")
def health_check():
    return {
        "status": "online",
        "service": "Quantum Port-to-Market Optimizer Backend",
        "version": "2.0.0",
        "modules": {
            "classical_solver": "Google OR-Tools (Active)",
            "clustering": "K-Means Capacity-Aware (Active)",
            "distance_engine": "Haversine & Matrix Engine (Active)",
            "quantum_solver": "Qiskit AerSimulator QAOA (Active)",
            "route_repair": "Feasibility & Cheapest-Insertion Repair (Active)",
            "job_store": "SQLite Persistence (Active)",
        },
    }


@app.post("/api/auth/signup")
def signup(payload: SignupRequest):
    existing = get_user_by_email(payload.email)
    if existing:
        raise HTTPException(status_code=400, detail="An account with this email already exists.")
    pw_hash = _hash_password(payload.password)
    user = create_user(payload.name, payload.email, pw_hash)
    token = secrets.token_urlsafe(24)
    return {"user": user, "token": token, "message": "Account created successfully"}


@app.post("/api/auth/login")
def login(payload: LoginRequest):
    user = get_user_by_email(payload.email)
    if not user or not _verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    token = secrets.token_urlsafe(24)
    return {
        "user": {"id": user["id"], "name": user["name"], "email": user["email"]},
        "token": token,
        "message": "Login successful",
    }


@app.get("/api/scenarios")
def list_scenarios():
    return {
        "scenarios": [
            {
                "id": "chennai",
                "name": "Chennai Real Port to Wholesale Markets (13 Stops)",
                "file": "scenario_chennai.json",
                "num_locations": 13,
            },
            {
                "id": "small_test",
                "name": "Chennai North Quick-Test (5 Stops)",
                "file": "scenario_small_test.json",
                "num_locations": 5,
            },
        ]
    }


@app.get("/api/scenario/{scenario_id}")
def get_scenario(scenario_id: str):
    filename = "scenario_chennai.json" if scenario_id == "chennai" else "scenario_small_test.json"
    scenario_path = os.path.join(DATA_DIR, filename)
    if not os.path.exists(scenario_path):
        raise HTTPException(status_code=404, detail=f"Scenario '{scenario_id}' not found.")
    with open(scenario_path, "r") as f:
        return json.load(f)


@app.post("/api/distance/matrix")
def calculate_matrix(locations: List[Location]):
    loc_dicts = [loc.model_dump() for loc in locations]
    dist_mat = compute_distance_matrix(loc_dicts)
    time_mat = compute_travel_time_matrix(dist_mat)
    return {
        "num_locations": len(locations),
        "distance_matrix_km": dist_mat,
        "travel_time_matrix_hours": time_mat,
    }


@app.post("/api/cluster/workload")
def cluster_workload(payload: OptimizeRequest):
    loc_dicts = [loc.model_dump() for loc in payload.locations]
    fleet_dicts = [trk.model_dump() for trk in payload.fleet]
    depot = next((l for l in loc_dicts if l["type"] == "port" or l.get("demand_kg", 0) == 0), loc_dicts[0])
    markets = [l for l in loc_dicts if l["location_id"] != depot["location_id"]]
    clusters = cluster_deliveries_capacity_aware(depot, markets, fleet_dicts)
    return {"scenario": payload.scenario_name, "clusters": clusters}


def _run_quantum_pipeline(
    loc_dicts: List[Dict[str, Any]],
    dist_matrix: List[List[float]],
    fleet_dicts: List[Dict[str, Any]],
    depot_index: int,
    p_layers: int,
    shots: int,
) -> Dict[str, Any]:
    start_time = time.time()
    depot = loc_dicts[depot_index]
    markets = [loc for idx, loc in enumerate(loc_dicts) if idx != depot_index]
    clusters = cluster_deliveries_capacity_aware(depot, markets, fleet_dicts)

    id_to_idx = {loc["location_id"]: idx for idx, loc in enumerate(loc_dicts)}
    quantum_routes = []
    total_dist_km = 0.0
    total_cost_usd = 0.0
    total_qubits = 0
    max_depth = 0
    total_gates = 0
    total_repaired = 0

    for c in clusters:
        bundle_locs = [depot] + c["markets"]
        bundle_indices = [id_to_idx[loc["location_id"]] for loc in bundle_locs]
        sub_matrix = [[dist_matrix[i][j] for j in bundle_indices] for i in bundle_indices]

        q_res = solve_subproblem_qaoa(
            locations=bundle_locs,
            distance_matrix=sub_matrix,
            truck=c["truck"],
            p_layers=p_layers,
            shots=shots,
        )
        q_res.pop("_route_indices", None)
        quantum_routes.append(q_res)
        total_dist_km += q_res["distance_km"]
        total_cost_usd += q_res["cost_usd"]

        qs = q_res.get("quantum_stats", {})
        total_qubits += qs.get("num_qubits", 0)
        max_depth = max(max_depth, qs.get("circuit_depth", 0))
        total_gates += qs.get("gate_count", 0)
        total_repaired += qs.get("missing_stops_repaired", 0)

    exec_ms = round((time.time() - start_time) * 1000, 2)
    total_dist_km = round(total_dist_km, 2)
    total_cost_usd = round(total_cost_usd, 2)

    return {
        "status": "OPTIMAL_HYBRID",
        "solver": "Hybrid K-Means + QAOA (Qiskit Aer) + Route Repair",
        "total_distance_km": total_dist_km,
        "total_cost_usd": total_cost_usd,
        "total_travel_time_hours": round(total_dist_km / 30.0, 2),
        "num_vehicles_used": sum(1 for r in quantum_routes if r["stops_count"] > 0),
        "execution_time_ms": exec_ms,
        "circuit_summary": {
            "total_qubits_across_clusters": total_qubits,
            "max_circuit_depth": max_depth,
            "total_gate_count": total_gates,
            "total_stops_repaired": total_repaired,
            "constraint_violations_after_repair": 0,
            "simulator": "Qiskit AerSimulator",
        },
        "routes": quantum_routes,
        "clustering_summary": clusters,
    }


@app.post("/api/optimize/classical", response_model=OptimizeResponse)
def optimize_classical(payload: OptimizeRequest):
    loc_dicts = [loc.model_dump() for loc in payload.locations]
    fleet_dicts = [trk.model_dump() for trk in payload.fleet]
    dist_matrix = (
        payload.distance_matrix_km
        if payload.distance_matrix_km and len(payload.distance_matrix_km) == len(loc_dicts)
        else compute_distance_matrix(loc_dicts)
    )
    depot_index = next((i for i, l in enumerate(loc_dicts) if l.get("type") == "port"), 0)
    depot = loc_dicts[depot_index]
    markets = [loc for idx, loc in enumerate(loc_dicts) if idx != depot_index]

    try:
        clustering_summary = cluster_deliveries_capacity_aware(depot, markets, fleet_dicts)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    result = solve_cvrp_classical(loc_dicts, dist_matrix, fleet_dicts, depot_index=depot_index)
    if result.get("status") != "OPTIMAL":
        raise HTTPException(status_code=400, detail=result.get("message", "Classical solver failed."))

    job_id = save_job(
        scenario_name=payload.scenario_name or "Custom Scenario",
        mode="classical",
        result_payload=result,
        classical_distance_km=result["total_distance_km"],
        classical_cost_usd=result["total_cost_usd"],
    )

    return OptimizeResponse(
        job_id=job_id,
        scenario_name=payload.scenario_name or "Custom Scenario",
        status=result["status"],
        solver=result["solver"],
        total_distance_km=result["total_distance_km"],
        total_cost_usd=result["total_cost_usd"],
        total_travel_time_hours=result["total_travel_time_hours"],
        num_vehicles_used=result["num_vehicles_used"],
        execution_time_ms=result["execution_time_ms"],
        routes=result["routes"],
        clustering_summary=clustering_summary,
    )


@app.post("/api/optimize/quantum")
def optimize_quantum(payload: OptimizeRequest):
    loc_dicts = [loc.model_dump() for loc in payload.locations]
    fleet_dicts = [trk.model_dump() for trk in payload.fleet]
    dist_matrix = (
        payload.distance_matrix_km
        if payload.distance_matrix_km and len(payload.distance_matrix_km) == len(loc_dicts)
        else compute_distance_matrix(loc_dicts)
    )
    depot_index = next((i for i, l in enumerate(loc_dicts) if l.get("type") == "port"), 0)

    try:
        q_result = _run_quantum_pipeline(
            loc_dicts, dist_matrix, fleet_dicts, depot_index, payload.p_layers, payload.shots
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    job_id = save_job(
        scenario_name=payload.scenario_name or "Custom Scenario",
        mode="quantum",
        result_payload=q_result,
        quantum_distance_km=q_result["total_distance_km"],
        quantum_cost_usd=q_result["total_cost_usd"],
    )
    q_result["job_id"] = job_id
    q_result["scenario_name"] = payload.scenario_name or "Custom Scenario"
    return q_result


@app.post("/api/optimize/hybrid-compare")
def optimize_hybrid_compare(payload: OptimizeRequest):
    """
    Runs Google OR-Tools (Classical) and Qiskit Aer QAOA (Hybrid Quantum) side-by-side
    and returns a head-to-head benchmark comparison.
    """
    loc_dicts = [loc.model_dump() for loc in payload.locations]
    fleet_dicts = [trk.model_dump() for trk in payload.fleet]
    dist_matrix = (
        payload.distance_matrix_km
        if payload.distance_matrix_km and len(payload.distance_matrix_km) == len(loc_dicts)
        else compute_distance_matrix(loc_dicts)
    )
    depot_index = next((i for i, l in enumerate(loc_dicts) if l.get("type") == "port"), 0)

    classical_res = solve_cvrp_classical(loc_dicts, dist_matrix, fleet_dicts, depot_index=depot_index)
    if classical_res.get("status") != "OPTIMAL":
        raise HTTPException(status_code=400, detail=classical_res.get("message", "Classical solver failed."))

    try:
        quantum_res = _run_quantum_pipeline(
            loc_dicts, dist_matrix, fleet_dicts, depot_index, payload.p_layers, payload.shots
        )
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    c_dist = classical_res["total_distance_km"]
    q_dist = quantum_res["total_distance_km"]
    optimality_gap_pct = round(((q_dist - c_dist) / c_dist) * 100.0, 2) if c_dist > 0 else 0.0

    comparison = {
        "classical_distance_km": c_dist,
        "quantum_distance_km": q_dist,
        "distance_gap_km": round(q_dist - c_dist, 2),
        "optimality_gap_pct": optimality_gap_pct,
        "classical_cost_usd": classical_res["total_cost_usd"],
        "quantum_cost_usd": quantum_res["total_cost_usd"],
        "classical_time_hours": classical_res["total_travel_time_hours"],
        "quantum_time_hours": quantum_res["total_travel_time_hours"],
        "classical_runtime_ms": classical_res["execution_time_ms"],
        "quantum_runtime_ms": quantum_res["execution_time_ms"],
        "classical_vehicles_used": classical_res["num_vehicles_used"],
        "quantum_vehicles_used": quantum_res["num_vehicles_used"],
        "classical_violations": 0,
        "quantum_violations": 0,
    }

    combined = {
        "scenario_name": payload.scenario_name or "Hybrid Benchmark",
        "comparison": comparison,
        "classical": classical_res,
        "quantum": quantum_res,
    }

    job_id = save_job(
        scenario_name=combined["scenario_name"],
        mode="hybrid_compare",
        result_payload=combined,
        classical_distance_km=c_dist,
        quantum_distance_km=q_dist,
        classical_cost_usd=classical_res["total_cost_usd"],
        quantum_cost_usd=quantum_res["total_cost_usd"],
    )
    combined["job_id"] = job_id
    return combined


@app.post("/api/optimize/reoptimize")
def dynamic_reoptimize(payload: ReoptimizeRequest):
    """
    Dynamic Re-Optimization Service: applies traffic factor, removes blocked stops,
    or injects new real-time delivery requests and re-runs the hybrid benchmark.
    """
    loc_dicts = [loc.model_dump() for loc in payload.locations]
    blocked = set(payload.blocked_location_ids or [])
    loc_dicts = [l for l in loc_dicts if l["location_id"] not in blocked or l["type"] == "port"]
    if payload.new_stops:
        loc_dicts.extend([s.model_dump() for s in payload.new_stops])

    dist_matrix = compute_distance_matrix(loc_dicts)
    if payload.traffic_factor != 1.0:
        dist_matrix = [[round(d * payload.traffic_factor, 2) for d in row] for row in dist_matrix]

    opt_req = OptimizeRequest(
        scenario_name=payload.scenario_name,
        locations=[Location(**l) for l in loc_dicts],
        fleet=payload.fleet,
        distance_matrix_km=dist_matrix,
        p_layers=payload.p_layers,
        shots=payload.shots,
    )
    return optimize_hybrid_compare(opt_req)


@app.get("/api/jobs")
def get_jobs_history(limit: int = 20):
    return {"jobs": list_jobs(limit=limit)}


@app.get("/api/jobs/{job_id}")
def get_job_detail(job_id: str):
    job = get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found.")
    return job


# Serve built React frontend if present (without shadowing /api/*)
if os.path.isdir(FRONTEND_DIST_DIR):
    app.mount("/", StaticFiles(directory=FRONTEND_DIST_DIR, html=True), name="frontend")
else:
    @app.get("/")
    def root():
        return health_check()
