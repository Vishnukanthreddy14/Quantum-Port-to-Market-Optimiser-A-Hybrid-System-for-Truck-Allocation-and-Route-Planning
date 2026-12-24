import React, { useState, useEffect, useMemo } from 'react';
import {
  Play,
  Cpu,
  Truck,
  Activity,
  CheckCircle2,
  History,
  Sliders,
  MapPin,
  RefreshCw,
} from 'lucide-react';

const ROUTE_COLORS = ['#133f36', '#2563eb', '#9333ea', '#d97706'];

export default function OptimizerDashboard({ user }) {
  const [scenarioId, setScenarioId] = useState('chennai');
  const [scenario, setScenario] = useState(null);
  const [fleetLimit, setFleetLimit] = useState(3);
  const [costRate, setCostRate] = useState(1.6);
  const [pLayers, setPLayers] = useState(1);
  const [trafficFactor, setTrafficFactor] = useState(1.0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const [benchmark, setBenchmark] = useState(null);
  const [mapView, setMapView] = useState('classical'); // 'classical' | 'quantum'
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    loadScenario(scenarioId);
    loadJobs();
  }, [scenarioId]);

  const loadScenario = async (id) => {
    try {
      const res = await fetch(`/api/scenario/${id}`);
      if (!res.ok) throw new Error('Failed to load scenario');
      const data = await res.json();
      setScenario(data);
      setFleetLimit(data.fleet.length);
      setBenchmark(null);
    } catch (err) {
      setError(err.message);
    }
  };

  const loadJobs = async () => {
    try {
      const res = await fetch('/api/jobs?limit=8');
      if (res.ok) {
        const data = await res.json();
        setJobs(data.jobs || []);
      }
    } catch {
      // ignore if backend not yet ready
    }
  };

  const runHybridBenchmark = async () => {
    if (!scenario) return;
    setLoading(true);
    setError('');
    try {
      const activeFleet = scenario.fleet.slice(0, fleetLimit).map((t) => ({
        ...t,
        cost_per_km_usd: costRate,
      }));

      const endpoint =
        trafficFactor !== 1.0 ? '/api/optimize/reoptimize' : '/api/optimize/hybrid-compare';

      const body =
        trafficFactor !== 1.0
          ? {
              scenario_name: `${scenario.scenario_name} (${trafficFactor}x Traffic)`,
              locations: scenario.locations,
              fleet: activeFleet,
              traffic_factor: trafficFactor,
              p_layers: pLayers,
              shots: 512,
            }
          : {
              scenario_name: scenario.scenario_name,
              locations: scenario.locations,
              fleet: activeFleet,
              distance_matrix_km: scenario.distance_matrix_km,
              p_layers: pLayers,
              shots: 512,
            };

      const res = await fetch(endpoint, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || 'Optimization failed');
      setBenchmark(data);
      loadJobs();
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  // Compute SVG map projection bounds
  const mapProjection = useMemo(() => {
    if (!scenario?.locations?.length) return null;
    const lats = scenario.locations.map((l) => l.latitude);
    const lons = scenario.locations.map((l) => l.longitude);
    const minLat = Math.min(...lats);
    const maxLat = Math.max(...lats);
    const minLon = Math.min(...lons);
    const maxLon = Math.max(...lons);
    const padLat = (maxLat - minLat) * 0.14 || 0.02;
    const padLon = (maxLon - minLon) * 0.14 || 0.02;

    const project = (lat, lon) => {
      const x = ((lon - (minLon - padLon)) / (maxLon - minLon + 2 * padLon)) * 640;
      const y = 380 - ((lat - (minLat - padLat)) / (maxLat - minLat + 2 * padLat)) * 380;
      return { x, y };
    };
    return { project };
  }, [scenario]);

  const activeRoutes =
    benchmark && (mapView === 'classical' ? benchmark.classical.routes : benchmark.quantum.routes);

  return (
    <div className="bg-[#f6f9f4] min-h-[calc(100vh-96px)] py-10">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-end justify-between gap-4 mb-8 pb-6 border-b border-[#cfdbcd]">
          <div>
            <p className="text-[11px] font-semibold tracking-[0.16em] uppercase text-[#586f65] mb-2">
              HYBRID QUANTUM–CLASSICAL WORKBENCH {user ? `• ${user.name.toUpperCase()}` : ''}
            </p>
            <h1 className="font-['Space_Grotesk'] text-[36px] sm:text-[44px] font-normal text-[#133f36] tracking-tight leading-tight">
              Port-to-Market Route Optimizer
            </h1>
          </div>

          <button
            onClick={runHybridBenchmark}
            disabled={loading || !scenario}
            className="bg-[#133f36] hover:bg-[#0c2822] disabled:opacity-60 text-white px-7 h-[52px] rounded-xl text-[15px] font-medium flex items-center gap-2.5 shadow-sm transition-all cursor-pointer"
          >
            {loading ? (
              <>
                <RefreshCw className="w-4 h-4 animate-spin" />
                <span>Running OR-Tools + QAOA...</span>
              </>
            ) : (
              <>
                <Play className="w-4 h-4 fill-current" />
                <span>Run Hybrid Benchmark</span>
              </>
            )}
          </button>
        </div>

        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 text-red-700 rounded-xl text-[14px]">
            {error}
          </div>
        )}

        {/* Controls Panel */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4 mb-8 bg-white border border-[#cfdbcd] rounded-2xl p-6 shadow-sm">
          <div>
            <label className="block text-[11px] font-semibold uppercase tracking-wider text-[#586f65] mb-2">
              <MapPin className="w-3.5 h-3.5 inline mr-1" />
              Dataset Scenario
            </label>
            <select
              value={scenarioId}
              onChange={(e) => setScenarioId(e.target.value)}
              className="w-full bg-[#f6f9f4] border border-[#cfdbcd] rounded-lg px-3 py-2 text-[14px] text-[#133f36]"
            >
              <option value="chennai">Chennai Port (13 Stops)</option>
              <option value="small_test">Chennai North Quick-Test (5 Stops)</option>
            </select>
          </div>

          <div>
            <label className="block text-[11px] font-semibold uppercase tracking-wider text-[#586f65] mb-2">
              <Truck className="w-3.5 h-3.5 inline mr-1" />
              Fleet Size: {fleetLimit} Trucks
            </label>
            <input
              type="range"
              min={1}
              max={scenario?.fleet?.length || 3}
              value={fleetLimit}
              onChange={(e) => setFleetLimit(Number(e.target.value))}
              className="w-full accent-[#133f36]"
            />
          </div>

          <div>
            <label className="block text-[11px] font-semibold uppercase tracking-wider text-[#586f65] mb-2">
              <Sliders className="w-3.5 h-3.5 inline mr-1" />
              Fuel Rate: ${costRate.toFixed(2)} / km
            </label>
            <input
              type="range"
              min={1.0}
              max={3.0}
              step={0.1}
              value={costRate}
              onChange={(e) => setCostRate(Number(e.target.value))}
              className="w-full accent-[#133f36]"
            />
          </div>

          <div>
            <label className="block text-[11px] font-semibold uppercase tracking-wider text-[#586f65] mb-2">
              <Cpu className="w-3.5 h-3.5 inline mr-1" />
              QAOA Depth (p): {pLayers}
            </label>
            <select
              value={pLayers}
              onChange={(e) => setPLayers(Number(e.target.value))}
              className="w-full bg-[#f6f9f4] border border-[#cfdbcd] rounded-lg px-3 py-2 text-[14px] text-[#133f36]"
            >
              <option value={1}>p = 1 Layer (Fast NISQ)</option>
              <option value={2}>p = 2 Layers (Deeper Ansatz)</option>
            </select>
          </div>

          <div>
            <label className="block text-[11px] font-semibold uppercase tracking-wider text-[#586f65] mb-2">
              <Activity className="w-3.5 h-3.5 inline mr-1" />
              Traffic Factor: {trafficFactor.toFixed(1)}x
            </label>
            <input
              type="range"
              min={1.0}
              max={1.8}
              step={0.1}
              value={trafficFactor}
              onChange={(e) => setTrafficFactor(Number(e.target.value))}
              className="w-full accent-[#133f36]"
            />
          </div>
        </div>

        {/* Head-to-Head Comparison Metrics */}
        {benchmark && (
          <div className="grid grid-cols-2 lg:grid-cols-6 gap-4 mb-8">
            <div className="bg-white border border-[#cfdbcd] rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#586f65] mb-1">
                Classical Distance
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36]">
                {benchmark.comparison.classical_distance_km} km
              </p>
              <p className="text-[12px] text-[#586f65]">
                ${benchmark.comparison.classical_cost_usd} • {benchmark.comparison.classical_runtime_ms} ms
              </p>
            </div>

            <div className="bg-[#d8edc9]/60 border border-[#133f36]/20 rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#133f36] mb-1">
                Quantum QAOA Dist
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36]">
                {benchmark.comparison.quantum_distance_km} km
              </p>
              <p className="text-[12px] text-[#133f36]/80">
                ${benchmark.comparison.quantum_cost_usd} • {benchmark.comparison.quantum_runtime_ms} ms
              </p>
            </div>

            <div className="bg-white border border-[#cfdbcd] rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#586f65] mb-1">
                Optimality Gap
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36]">
                {benchmark.comparison.optimality_gap_pct >= 0 ? '+' : ''}
                {benchmark.comparison.optimality_gap_pct}%
              </p>
              <p className="text-[12px] text-[#586f65]">
                Δ {benchmark.comparison.distance_gap_km} km vs OR-Tools
              </p>
            </div>

            <div className="bg-white border border-[#cfdbcd] rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#586f65] mb-1">
                Total Qubits
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36]">
                {benchmark.quantum.circuit_summary.total_qubits_across_clusters}
              </p>
              <p className="text-[12px] text-[#586f65]">
                Max Depth: {benchmark.quantum.circuit_summary.max_circuit_depth}
              </p>
            </div>

            <div className="bg-white border border-[#cfdbcd] rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#586f65] mb-1">
                Circuit Gates
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36]">
                {benchmark.quantum.circuit_summary.total_gate_count}
              </p>
              <p className="text-[12px] text-[#586f65]">
                Qiskit AerSimulator
              </p>
            </div>

            <div className="bg-white border border-[#cfdbcd] rounded-2xl p-5">
              <p className="text-[11px] uppercase tracking-wider text-[#586f65] mb-1">
                Feasibility
              </p>
              <p className="font-['Space_Grotesk'] text-[26px] text-[#133f36] flex items-center gap-1.5">
                <CheckCircle2 className="w-6 h-6 text-emerald-700" />
                0 Violations
              </p>
              <p className="text-[12px] text-[#586f65]">
                Repaired: {benchmark.quantum.circuit_summary.total_stops_repaired} stops
              </p>
            </div>
          </div>
        )}

        {/* Map + Route Breakdown */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 mb-10">
          {/* Interactive SVG Geo Map */}
          <div className="lg:col-span-7 bg-white border border-[#cfdbcd] rounded-2xl p-6 shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
              <h2 className="font-['Space_Grotesk'] text-[20px] text-[#133f36]">
                Interactive Geo-Route Network
              </h2>
              {benchmark && (
                <div className="flex bg-[#f6f9f4] p-1 rounded-lg border border-[#cfdbcd]">
                  <button
                    onClick={() => setMapView('classical')}
                    className={`px-3 py-1 rounded-md text-[12px] font-medium transition-colors ${
                      mapView === 'classical'
                        ? 'bg-[#133f36] text-white'
                        : 'text-[#586f65] hover:text-[#133f36]'
                    }`}
                  >
                    Classical (OR-Tools)
                  </button>
                  <button
                    onClick={() => setMapView('quantum')}
                    className={`px-3 py-1 rounded-md text-[12px] font-medium transition-colors ${
                      mapView === 'quantum'
                        ? 'bg-[#133f36] text-white'
                        : 'text-[#586f65] hover:text-[#133f36]'
                    }`}
                  >
                    Quantum (QAOA)
                  </button>
                </div>
              )}
            </div>

            {mapProjection && scenario && (
              <svg
                viewBox="0 0 640 380"
                className="w-full h-[360px] bg-[#f6f9f4] rounded-xl border border-[#cfdbcd]/60"
              >
                {/* Subtle grid */}
                {[95, 190, 285].map((y) => (
                  <line key={y} x1="0" y1={y} x2="640" y2={y} stroke="#cfdbcd" strokeDasharray="4 4" strokeWidth="0.7" />
                ))}
                {[160, 320, 480].map((x) => (
                  <line key={x} x1={x} y1="0" x2={x} y2="380" stroke="#cfdbcd" strokeDasharray="4 4" strokeWidth="0.7" />
                ))}

                {/* Route Polylines */}
                {activeRoutes &&
                  activeRoutes.map((route, rIdx) => {
                    if (!route.route_nodes || route.route_nodes.length < 2) return null;
                    const pts = route.route_nodes
                      .map((n) => {
                        const p = mapProjection.project(n.latitude, n.longitude);
                        return `${p.x},${p.y}`;
                      })
                      .join(' ');
                    return (
                      <polyline
                        key={route.truck_id}
                        fill="none"
                        stroke={ROUTE_COLORS[rIdx % ROUTE_COLORS.length]}
                        strokeWidth="3"
                        strokeOpacity="0.85"
                        points={pts}
                      />
                    );
                  })}

                {/* Location Pins */}
                {scenario.locations.map((loc) => {
                  const { x, y } = mapProjection.project(loc.latitude, loc.longitude);
                  const isPort = loc.type === 'port';
                  return (
                    <g key={loc.location_id}>
                      <circle
                        cx={x}
                        cy={y}
                        r={isPort ? 8 : 5.5}
                        fill={isPort ? '#dc2626' : '#133f36'}
                        stroke="#ffffff"
                        strokeWidth="2"
                      />
                      <text
                        x={x + 9}
                        y={y + 4}
                        fontSize="10"
                        fill="#133f36"
                        fontWeight={isPort ? '700' : '500'}
                      >
                        {isPort ? 'PORT' : loc.location_id}
                      </text>
                    </g>
                  );
                })}
              </svg>
            )}

            <div className="flex flex-wrap items-center gap-4 mt-4 text-[12px] text-[#586f65]">
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-full bg-red-600 inline-block" /> Chennai Port Depot
              </span>
              <span className="flex items-center gap-1.5">
                <span className="w-3 h-3 rounded-full bg-[#133f36] inline-block" /> Wholesale Markets ({scenario?.num_markets || 0})
              </span>
            </div>
          </div>

          {/* Turn-by-Turn Routes */}
          <div className="lg:col-span-5 bg-white border border-[#cfdbcd] rounded-2xl p-6 shadow-sm max-h-[480px] overflow-y-auto">
            <h2 className="font-['Space_Grotesk'] text-[20px] text-[#133f36] mb-4">
              {benchmark
                ? `${mapView === 'classical' ? 'Classical OR-Tools' : 'Quantum QAOA'} Turn-by-Turn Routes`
                : 'Fleet & Markets Ready'}
            </h2>

            {!benchmark ? (
              <div className="text-[14px] text-[#586f65] space-y-3">
                <p>
                  Configure your fleet size, fuel rate, QAOA circuit depth, and traffic multiplier above, then click{' '}
                  <strong className="text-[#133f36]">Run Hybrid Benchmark</strong>.
                </p>
                <div className="p-4 bg-[#f6f9f4] rounded-xl border border-[#cfdbcd]/70">
                  <p className="font-medium text-[#133f36] mb-1">Pipeline Execution Order:</p>
                  <ol className="list-decimal list-inside space-y-1 text-[13px]">
                    <li>Compute Haversine / Traffic-adjusted Distance Matrix</li>
                    <li>Capacity-Aware K-Means Delivery Bundling</li>
                    <li>Google OR-Tools CVRP Classical Baseline</li>
                    <li>QUBO + Qiskit AerSimulator QAOA Circuit Optimization</li>
                    <li>Feasibility Check & Cheapest-Insertion Repair</li>
                  </ol>
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                {activeRoutes.map((r, idx) => (
                  <div
                    key={r.truck_id}
                    className="p-4 rounded-xl bg-[#f6f9f4] border border-[#cfdbcd]"
                  >
                    <div className="flex items-center justify-between mb-1.5">
                      <span className="font-semibold text-[14px] text-[#133f36] flex items-center gap-2">
                        <span
                          className="w-3 h-3 rounded-full inline-block"
                          style={{ backgroundColor: ROUTE_COLORS[idx % ROUTE_COLORS.length] }}
                        />
                        {r.truck_id} • {r.truck_model}
                      </span>
                      <span className="text-[12px] font-medium text-[#133f36]">
                        {r.distance_km} km (${r.cost_usd})
                      </span>
                    </div>
                    <p className="text-[12px] text-[#586f65] mb-2">
                      Load: {r.assigned_load_kg} / {r.capacity_kg} kg • {r.stops_count} stops
                      {r.quantum_stats
                        ? ` • ${r.quantum_stats.num_qubits} qubits (depth ${r.quantum_stats.circuit_depth})`
                        : ''}
                    </p>
                    <p className="text-[12px] text-[#133f36] leading-relaxed">
                      {r.route_sequence.join(' → ')}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Job Store History */}
        <div className="bg-white border border-[#cfdbcd] rounded-2xl p-6 shadow-sm">
          <div className="flex items-center justify-between mb-4">
            <h2 className="font-['Space_Grotesk'] text-[20px] text-[#133f36] flex items-center gap-2">
              <History className="w-5 h-5" />
              Result & Job Store History
            </h2>
            <span className="text-[12px] text-[#586f65]">Persisted in SQLite</span>
          </div>

          {jobs.length === 0 ? (
            <p className="text-[14px] text-[#586f65]">No optimization jobs recorded yet. Run a benchmark to store results.</p>
          ) : (
            <div className="overflow-x-auto">
              <table className="w-full text-left text-[13px]">
                <thead>
                  <tr className="border-b border-[#cfdbcd] text-[#586f65]">
                    <th className="py-2 pr-4">Job ID</th>
                    <th className="py-2 pr-4">Scenario</th>
                    <th className="py-2 pr-4">Mode</th>
                    <th className="py-2 pr-4">Classical (km / $)</th>
                    <th className="py-2 pr-4">Quantum QAOA (km / $)</th>
                    <th className="py-2">Timestamp</th>
                  </tr>
                </thead>
                <tbody>
                  {jobs.map((j) => (
                    <tr key={j.job_id} className="border-b border-[#cfdbcd]/50 text-[#133f36]">
                      <td className="py-2.5 pr-4 font-mono text-[12px]">{j.job_id}</td>
                      <td className="py-2.5 pr-4">{j.scenario_name}</td>
                      <td className="py-2.5 pr-4 uppercase text-[11px] font-semibold">{j.mode}</td>
                      <td className="py-2.5 pr-4">
                        {j.classical_distance_km != null
                          ? `${j.classical_distance_km} km / $${j.classical_cost_usd}`
                          : '—'}
                      </td>
                      <td className="py-2.5 pr-4">
                        {j.quantum_distance_km != null
                          ? `${j.quantum_distance_km} km / $${j.quantum_cost_usd}`
                          : '—'}
                      </td>
                      <td className="py-2.5 text-[#586f65] text-[12px]">
                        {new Date(j.created_at).toLocaleString()}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
