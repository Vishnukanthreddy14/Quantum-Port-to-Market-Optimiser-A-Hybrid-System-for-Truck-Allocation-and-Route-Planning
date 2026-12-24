import os
import sys
import json
import requests
import pandas as pd
import streamlit as st
import folium
from streamlit_folium import st_folium

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BACKEND_DIR = os.path.join(PROJECT_ROOT, "backend")
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

st.set_page_config(
    page_title="Quantum Port-to-Market Optimizer",
    page_icon="🚚",
    layout="wide",
)

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.title("🚢 Quantum Port-to-Market Optimizer")
st.markdown(
    """
**A Hybrid Quantum–Classical System for Truck Allocation and Route Planning**  
Side-by-side benchmark of **Google OR-Tools (Classical)** and **Qiskit Aer QAOA (Quantum)** with Capacity-Aware **K-Means Clustering** and **Feasibility Route Repair**.
"""
)

st.sidebar.header("⚙️ Configuration & Scenario")
scenario_choice = st.sidebar.selectbox(
    "Choose Benchmark Dataset",
    [
        ("chennai", "Chennai Real Port to Wholesale Markets (13 Stops)"),
        ("small_test", "Chennai North Quick-Test (5 Stops)"),
    ],
    format_func=lambda x: x[1],
)
scenario_id = scenario_choice[0]


@st.cache_data
def fetch_scenario(sid: str):
    try:
        res = requests.get(f"{BACKEND_URL}/api/scenario/{sid}", timeout=3)
        if res.status_code == 200:
            return res.json()
    except Exception:
        pass
    fname = "scenario_chennai.json" if sid == "chennai" else "scenario_small_test.json"
    with open(os.path.join(DATA_DIR, fname), "r") as f:
        return json.load(f)


scenario_data = fetch_scenario(scenario_id)

st.sidebar.subheader("🚚 Fleet & Quantum Controls")
fleet_limit = st.sidebar.slider("Active Trucks", 1, len(scenario_data["fleet"]), len(scenario_data["fleet"]))
p_layers = st.sidebar.selectbox("QAOA Circuit Depth (p)", [1, 2], index=0)
shots = st.sidebar.selectbox("AerSimulator Shots", [256, 512, 1024], index=1)

active_fleet = scenario_data["fleet"][:fleet_limit]
st.sidebar.dataframe(pd.DataFrame(active_fleet)[["truck_id", "capacity_kg", "cost_per_km_usd"]])

tab_overview, tab_hybrid, tab_clustering = st.tabs(
    [
        "📍 Locations & Map",
        "⚡⚛️ Hybrid Benchmark (Classical vs QAOA)",
        "🧩 Workload Clustering (K-Means)",
    ]
)

with tab_overview:
    st.subheader("1. Port & Delivery Stop Network")
    locs = scenario_data["locations"]
    col1, col2 = st.columns([1, 1])
    with col1:
        st.dataframe(pd.DataFrame(locs)[["location_id", "name", "type", "demand_kg", "latitude", "longitude"]], height=400)
    with col2:
        depot = next(l for l in locs if l["type"] == "port")
        m = folium.Map(location=[depot["latitude"], depot["longitude"]], zoom_start=11)
        folium.Marker(
            [depot["latitude"], depot["longitude"]],
            popup=f"<b>DEPOT:</b> {depot['name']}",
            icon=folium.Icon(color="red", icon="home"),
        ).add_to(m)
        for l in locs:
            if l["type"] != "port":
                folium.Marker(
                    [l["latitude"], l["longitude"]],
                    popup=f"<b>{l['name']}</b><br>Demand: {l['demand_kg']} kg",
                    icon=folium.Icon(color="blue", icon="info-sign"),
                ).add_to(m)
        st_folium(m, width=550, height=400)

with tab_hybrid:
    st.subheader("2. Head-to-Head: Google OR-Tools vs Qiskit Aer QAOA")
    if st.button("🚀 Run Hybrid Classical + Quantum Benchmark", key="run_hybrid_btn"):
        with st.spinner("Running Google OR-Tools & Qiskit AerSimulator QAOA..."):
            payload = {
                "scenario_name": scenario_data["scenario_name"],
                "locations": scenario_data["locations"],
                "fleet": active_fleet,
                "distance_matrix_km": scenario_data["distance_matrix_km"],
                "p_layers": p_layers,
                "shots": shots,
            }
            try:
                res = requests.post(f"{BACKEND_URL}/api/optimize/hybrid-compare", json=payload, timeout=60)
                if res.status_code == 200:
                    st.session_state["hybrid_result"] = res.json()
                else:
                    st.error(f"Backend error: {res.text}")
            except Exception as exc:
                st.error(f"Ensure FastAPI backend is running on {BACKEND_URL}: {exc}")

    if "hybrid_result" in st.session_state:
        res = st.session_state["hybrid_result"]
        comp = res["comparison"]
        q_sum = res["quantum"]["circuit_summary"]

        m1, m2, m3, m4, m5 = st.columns(5)
        m1.metric("Classical Distance", f"{comp['classical_distance_km']} km", f"${comp['classical_cost_usd']}")
        m2.metric("Quantum QAOA Dist", f"{comp['quantum_distance_km']} km", f"Gap: {comp['optimality_gap_pct']}%")
        m3.metric("Total Qubits", f"{q_sum['total_qubits_across_clusters']}")
        m4.metric("Max Circuit Depth", f"{q_sum['max_circuit_depth']}")
        m5.metric("Violations", "0", f"Repaired: {q_sum['total_stops_repaired']}")

        col_c, col_q = st.columns(2)
        with col_c:
            st.markdown("### 🔵 Classical Routes (OR-Tools)")
            for r in res["classical"]["routes"]:
                if r["stops_count"] > 0:
                    st.info(f"**{r['truck_id']}** ({r['distance_km']} km, ${r['cost_usd']}): " + " → ".join(r["route_sequence"]))
        with col_q:
            st.markdown("### 🟢 Quantum Routes (QAOA + Repair)")
            for r in res["quantum"]["routes"]:
                if r["stops_count"] > 0:
                    qs = r["quantum_stats"]
                    st.success(
                        f"**{r['truck_id']}** ({r['distance_km']} km, {qs['num_qubits']} qubits, depth {qs['circuit_depth']}): "
                        + " → ".join(r["route_sequence"])
                    )

with tab_clustering:
    st.subheader("3. Capacity-Aware K-Means Delivery Bundling")
    from services.clustering_service import cluster_deliveries_capacity_aware

    depot = scenario_data["locations"][0]
    markets = scenario_data["locations"][1:]
    clusters = cluster_deliveries_capacity_aware(depot, markets, active_fleet)
    for c in clusters:
        st.markdown(f"#### 📦 {c['truck']['truck_id']} ({c['truck']['model']}) — {c['total_demand_kg']} / {c['truck']['capacity_kg']} kg")
        st.dataframe(pd.DataFrame(c["markets"])[["location_id", "name", "demand_kg"]], use_container_width=True)
