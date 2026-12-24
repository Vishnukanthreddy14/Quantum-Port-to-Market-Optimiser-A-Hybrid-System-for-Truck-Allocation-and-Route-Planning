from typing import List, Dict, Any, Tuple
import numpy as np

def build_tsp_qubo(
    locations: List[Dict[str, Any]],
    distance_matrix: List[List[float]],
    penalty_multiplier: float = 100.0
) -> Dict[str, Any]:
    """
    Formulates a Traveling Salesperson Problem (TSP) bundle into a QUBO (Quadratic Unconstrained Binary Optimization).
    For a cluster of N stops (including depot):
      Binary variables x_{i, t} = 1 if stop i is visited at time step t.
      Number of qubits required = N * N (or (N-1)*(N-1) when depot is fixed).
    """
    N = len(locations)
    # Total binary variables
    num_vars = N * N

    # Linear and Quadratic coefficients in QUBO dictionary format: Q[(u, v)]
    Q: Dict[Tuple[int, int], float] = {}

    def var_idx(i: int, t: int) -> int:
        return i * N + t

    # Penalty for constraint 1: Each time step t must have exactly one stop
    P = penalty_multiplier * np.max(distance_matrix) if np.max(distance_matrix) > 0 else 100.0

    for t in range(N):
        for i in range(N):
            idx_i = var_idx(i, t)
            # (sum_i x_{i,t} - 1)^2 = sum_i x_{i,t}^2 + 2 sum_{i<j} x_{i,t} x_{j,t} - 2 sum_i x_{i,t} + 1
            # Since x^2 = x for binary: (1 - 2) * P = -P for linear term
            Q[(idx_i, idx_i)] = Q.get((idx_i, idx_i), 0.0) - P
            for j in range(i + 1, N):
                idx_j = var_idx(j, t)
                Q[(idx_i, idx_j)] = Q.get((idx_i, idx_j), 0.0) + 2 * P

    # Penalty for constraint 2: Each stop i must be visited exactly once
    for i in range(N):
        for t in range(N):
            idx_t = var_idx(i, t)
            Q[(idx_t, idx_t)] = Q.get((idx_t, idx_t), 0.0) - P
            for s in range(t + 1, N):
                idx_s = var_idx(i, s)
                Q[(idx_t, idx_s)] = Q.get((idx_t, idx_s), 0.0) + 2 * P

    # Objective: Minimize distance sum_{t} sum_{i, j} D[i][j] * x_{i, t} * x_{j, (t+1)%N}
    for t in range(N):
        next_t = (t + 1) % N
        for i in range(N):
            for j in range(N):
                if i != j:
                    u = var_idx(i, t)
                    v = var_idx(j, next_t)
                    dist = float(distance_matrix[i][j])
                    pair = (min(u, v), max(u, v))
                    Q[pair] = Q.get(pair, 0.0) + dist

    return {
        "num_locations": N,
        "num_qubits": num_vars,
        "penalty_weight": P,
        "qubo_matrix_terms_count": len(Q),
        "qubo_dict": {f"{k[0]},{k[1]}": v for k, v in Q.items()}
    }
