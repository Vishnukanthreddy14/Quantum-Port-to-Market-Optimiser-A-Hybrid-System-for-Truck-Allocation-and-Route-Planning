import React from 'react';

const approachData = {
  existing: {
    breadcrumb: 'HOME  /  EXISTING APPROACH',
    title: 'The existing\napproach.',
    subtitle: 'Classical computing • Google OR-Tools CVRP Baseline',
    status: 'ACTIVE IN BACKEND',
    summary:
      'Industrial logistics relies on deterministic and metaheuristic classical solvers like Google OR-Tools using Path Cheapest Arc initialization and Guided Local Search.',
    cards: [
      {
        num: '01',
        title: 'Problem & Constraints',
        desc: 'Models Capacitated Vehicle Routing (CVRP) from Chennai Port Depot to 12 wholesale markets, enforcing truck payload limits (3.5T–4.5T) and closed-loop return.',
        status: 'VERIFIED',
      },
      {
        num: '02',
        title: 'Methodology',
        desc: 'Computes symmetric Haversine & road distance matrices, scales distances to integer meters, and runs OR-Tools Guided Local Search in ~3 ms.',
        status: '136.13 KM OPTIMAL',
      },
      {
        num: '03',
        title: 'Strengths & Limits',
        desc: 'Provides a 100% feasible benchmark ($222.11 total fuel cost across 3 trucks), though combinatorial route spaces grow factorially (N!) at city scale.',
        status: 'BASELINE READY',
      },
    ],
    nextTitle: 'Next: Proposed quantum',
    nextKey: 'quantum',
  },
  quantum: {
    breadcrumb: 'HOME  /  PROPOSED QUANTUM',
    title: 'A quantum\nperspective.',
    subtitle: 'Quantum computing • QUBO & QAOA on Qiskit AerSimulator',
    status: 'ACTIVE IN BACKEND',
    summary:
      'Translates single-truck delivery bundles into Quadratic Unconstrained Binary Optimization (QUBO) matrices, mapped to Ising Hamiltonians and solved via QAOA.',
    cards: [
      {
        num: '01',
        title: 'QUBO Formulation',
        desc: 'Encodes stop-to-timestep assignments as binary variables x_{i,t} with depot fixed at t=0, reducing qubit requirements from N² to (N−1)².',
        status: 'ISING MAPPED',
      },
      {
        num: '02',
        title: 'QAOA Circuit & COBYLA',
        desc: 'Constructs parameterized cost U(C, γ) and mixer U(B, β) layers, optimizing angles classically with COBYLA over Qiskit AerSimulator shots.',
        status: 'QISKIT AER',
      },
      {
        num: '03',
        title: 'NISQ Telemetry',
        desc: 'Tracks qubit count, transpiled circuit depth, CX entangling gate counts, and lowest-energy bitstring distributions for each cluster.',
        status: 'LIVE METRICS',
      },
    ],
    nextTitle: 'Next: Hybrid system',
    nextKey: 'hybrid',
  },
  hybrid: {
    breadcrumb: 'HOME  /  HYBRID SYSTEM',
    title: 'Two paradigms.\nOne system.',
    subtitle: 'Classical K-Means + Quantum QAOA + Feasibility Repair',
    status: 'PRODUCTION READY',
    summary:
      'Combines classical spatial decomposition with quantum route search and deterministic post-processing so NISQ hardware constraints never compromise delivery completeness.',
    cards: [
      {
        num: '01',
        title: 'Capacity-Aware Clustering',
        desc: 'Scikit-Learn K-Means groups nearby markets into 3–5 stop truck bundles respecting payload capacities so every subproblem fits within 9–16 qubits.',
        status: 'K-MEANS',
      },
      {
        num: '02',
        title: 'Route Repair Engine',
        desc: 'Decodes noisy QAOA bitstrings, removes duplicate visits, and greedily inserts any skipped markets at minimum detour cost for 0 constraint violations.',
        status: '100% FEASIBLE',
      },
      {
        num: '03',
        title: 'Head-to-Head Benchmark',
        desc: 'Runs OR-Tools and QAOA side-by-side, logging distance optimality gap %, fuel cost delta, circuit depth, and dynamic traffic re-optimization to SQLite.',
        status: 'BENCHMARKED',
      },
    ],
    nextTitle: 'Explore existing approach',
    nextKey: 'existing',
  },
};

export default function DetailPage({ type, onNavigate }) {
  const data = approachData[type] || approachData.existing;

  return (
    <div className="bg-[#f6f9f4] min-h-[calc(100vh-96px)] py-12 lg:py-16">
      <div className="max-w-[1440px] mx-auto px-6 sm:px-12 lg:px-20">
        <p className="text-[11px] font-medium tracking-[0.16em] uppercase text-[#586f65] mb-8">
          {data.breadcrumb}
        </p>

        <div className="flex flex-col md:flex-row md:items-start justify-between gap-6 mb-12">
          <div>
            <h1 className="font-['Space_Grotesk'] text-[52px] sm:text-[68px] lg:text-[72px] font-normal text-[#133f36] leading-[1.08] tracking-[-0.03em] whitespace-pre-line mb-6">
              {data.title}
            </h1>
            <p className="text-[20px] font-normal text-[#586f65] max-w-2xl">
              {data.subtitle}
            </p>
          </div>

          <div className="self-start flex items-center gap-3">
            <span className="inline-block bg-[#d8edc9] text-[#133f36] text-[10px] font-semibold tracking-[0.14em] uppercase px-5 py-2.5 rounded-full border border-[#cfdbcd]">
              {data.status}
            </span>
            <button
              onClick={() => onNavigate('optimizer')}
              className="bg-[#133f36] hover:bg-[#0c2822] text-white text-[13px] font-medium px-5 py-2.5 rounded-full transition-colors"
            >
              Open Live Optimizer ↗
            </button>
          </div>
        </div>

        <div className="w-full h-px bg-[#cfdbcd] my-10" />

        <div className="mb-12 max-w-3xl">
          <h2 className="font-['Space_Grotesk'] text-[30px] sm:text-[34px] font-normal text-[#133f36] mb-3">
            Architecture & Implementation
          </h2>
          <p className="text-[16px] font-normal text-[#586f65] leading-relaxed">
            {data.summary}
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 lg:gap-8 mb-16">
          {data.cards.map((card) => (
            <div
              key={card.num}
              className="bg-white border border-[#cfdbcd] rounded-2xl p-8 flex flex-col justify-between shadow-sm"
            >
              <div>
                <div className="flex items-center justify-between mb-6">
                  <span className="font-['Space_Grotesk'] text-[14px] font-medium text-[#586f65]">
                    {card.num}
                  </span>
                  <span className="text-[10px] font-semibold tracking-[0.14em] uppercase bg-[#e7efdf] text-[#133f36] px-3 py-1 rounded-full">
                    {card.status}
                  </span>
                </div>
                <h3 className="font-['Space_Grotesk'] text-[22px] font-medium text-[#133f36] mb-3">
                  {card.title}
                </h3>
                <p className="text-[14px] text-[#586f65] leading-relaxed">
                  {card.desc}
                </p>
              </div>
            </div>
          ))}
        </div>

        <div className="flex flex-wrap items-center justify-between gap-4 pt-6 border-t border-[#cfdbcd]">
          <button
            onClick={() => onNavigate('home')}
            className="text-[14px] font-medium text-[#133f36] hover:underline"
          >
            ← Back to home
          </button>
          <button
            onClick={() => onNavigate(data.nextKey)}
            className="bg-[#133f36] hover:bg-[#0c2822] text-white px-6 py-3 rounded-lg text-[14px] font-medium transition-colors"
          >
            {data.nextTitle} →
          </button>
        </div>
      </div>
    </div>
  );
}
