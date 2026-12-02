"""Relative concentration, capability networks and network stability (E08, F10-F12).

Three distinct quantities (never to be confused):
    aggregate capability       Q = sum_i L_i
    absolute differences       L_i - L_j (and their variance)
    relative concentration     H = sum_i p_i^2, p_i = L_i / Q  (Herfindahl-Hirschman index)

Identity (exact, for any differentiable positive L):
    dH/dt = (2/Q) sum_i (p_i - H) dL_i/dt

Two-participant model:
    dL1/dt = g1 L1 + d (L2 - L1),  dL2/dt = g2 L2 + d (L1 - L2)
    dp/dt  = (g1 - g2) p (1 - p) + d (1 - 2p)
    dH/dt  = 2 (2p - 1) dp/dt
Interior equilibrium for Delta = g1 - g2 != 0, d > 0:
    p* = [(Delta - 2d) + sqrt(Delta^2 + 4 d^2)] / (2 Delta)   (in (0,1), stable)

Network stability: for X' = [I_N (x) A - L (x) I_m] X with symmetric Laplacian L of a connected
graph, the uniform mode evolves with A and non-uniform modes with A - l_k I. Absolute
synchronisation (non-uniform modes decay) iff alpha(A) < l_2 where alpha is the spectral
abscissa (max real part of eigenvalues) and l_2 the algebraic connectivity. This is a statement
about ABSOLUTE differences in homogeneous linear networks only.
"""
from __future__ import annotations

import math
from typing import Dict, Optional, Sequence

import numpy as np
from scipy.integrate import solve_ivp


def shares(L: np.ndarray) -> np.ndarray:
    L = np.asarray(L, dtype=float)
    if np.any(L < 0):
        raise ValueError("leadership scores must be non-negative for share-based concentration")
    Q = L.sum(axis=-1, keepdims=True)
    return L / Q


def hhi(L: np.ndarray) -> np.ndarray:
    p = shares(L)
    return (p ** 2).sum(axis=-1)


def hhi_derivative(L: np.ndarray, Ldot: np.ndarray) -> float:
    L = np.asarray(L, float)
    Ldot = np.asarray(Ldot, float)
    Q = L.sum()
    p = L / Q
    H = (p ** 2).sum()
    return float(2.0 / Q * ((p - H) * Ldot).sum())


def hhi_decomposition(L: np.ndarray, components: Dict[str, np.ndarray]) -> Dict[str, float]:
    """Split dH/dt into additive contributions from named components of dL/dt (linear in Ldot)."""
    return {name: hhi_derivative(L, comp) for name, comp in components.items()}


# ----------------------------------------------------------------------------- two-participant model

def two_player_rhs(t, L, g1, g2, d):
    L1, L2 = L
    return [g1 * L1 + d * (L2 - L1), g2 * L2 + d * (L1 - L2)]


def two_player_pdot(p: float, g1: float, g2: float, d: float) -> float:
    return (g1 - g2) * p * (1 - p) + d * (1 - 2 * p)


def two_player_Hdot(p: float, g1: float, g2: float, d: float) -> float:
    return 2 * (2 * p - 1) * two_player_pdot(p, g1, g2, d)


def two_player_equilibrium(g1: float, g2: float, d: float) -> Optional[float]:
    """Stable equilibrium share of participant 1."""
    D = g1 - g2
    if d < 0:
        raise ValueError("d must be non-negative")
    if abs(D) < 1e-15:
        return 0.5 if d > 0 else None  # d=0, D=0: every p is an equilibrium
    if d == 0:
        return 1.0 if D > 0 else 0.0
    return ((D - 2 * d) + math.sqrt(D * D + 4 * d * d)) / (2 * D)


def two_player_stability(p_star: float, g1: float, g2: float, d: float) -> float:
    """Derivative of pdot at p*: negative => locally stable."""
    D = g1 - g2
    return D * (1 - 2 * p_star) - 2 * d


def simulate_two_player(L0, g1, g2, d, t_end, n=400) -> Dict[str, np.ndarray]:
    t = np.linspace(0, t_end, n)
    sol = solve_ivp(two_player_rhs, (0, t_end), L0, t_eval=t, args=(g1, g2, d), rtol=1e-10, atol=1e-12)
    L = sol.y.T
    return {"t": sol.t, "L": L, "p": L[:, 0] / L.sum(1), "H": hhi(L), "Q": L.sum(1), "gap": L[:, 0] - L[:, 1]}


# ----------------------------------------------------------------------------- multi-participant capability network

CAPABILITY_DIMS = ["compute", "algorithms", "research", "deployment", "data_distribution", "institutions"]


def laplacian(W: np.ndarray) -> np.ndarray:
    W = np.asarray(W, float)
    return np.diag(W.sum(1)) - W


def spectral_abscissa(M: np.ndarray) -> float:
    return float(np.max(np.real(np.linalg.eigvals(M))))


def algebraic_connectivity(W: np.ndarray) -> float:
    ev = np.sort(np.real(np.linalg.eigvals(laplacian(W))))
    return float(ev[1])


def network_capability_rhs(X: np.ndarray, A_list: Sequence[np.ndarray], W: np.ndarray, U: np.ndarray) -> np.ndarray:
    """dx_i/dt = A_i x_i + sum_j W_ij (x_j - x_i) + u_i.  X has shape (N, m).

    W need not be symmetric (asymmetric diffusion: W_ij is the rate at which i absorbs j's capabilities).
    """
    N = X.shape[0]
    out = np.empty_like(X)
    for i in range(N):
        out[i] = A_list[i] @ X[i] + (W[i][:, None] * (X - X[i])).sum(0) + U[i]
    return out


def simulate_capability_network(X0, A_list, W, U, t_end, n=400) -> Dict[str, np.ndarray]:
    N, m = X0.shape

    def rhs(t, y):
        return network_capability_rhs(y.reshape(N, m), A_list, W, U).ravel()

    t = np.linspace(0, t_end, n)
    sol = solve_ivp(rhs, (0, t_end), X0.ravel(), t_eval=t, rtol=1e-9, atol=1e-11)
    X = sol.y.T.reshape(len(sol.t), N, m)
    return {"t": sol.t, "X": X}


def leadership(X: np.ndarray, w: np.ndarray, normalise: Optional[np.ndarray] = None) -> np.ndarray:
    """L_i = w^T x_i (optionally after dividing each dimension by `normalise`)."""
    Xn = X / normalise if normalise is not None else X
    return Xn @ w


def synchronisation_condition(A: np.ndarray, W: np.ndarray) -> Dict[str, float]:
    """Restricted condition alpha(A) < l_2 for homogeneous linear dynamics with symmetric W."""
    if not np.allclose(W, W.T):
        raise ValueError("condition derived only for symmetric diffusion")
    a = spectral_abscissa(A)
    l2 = algebraic_connectivity(W)
    return {"alpha_A": a, "lambda_2": l2, "synchronises": a < l2}


def nonuniform_mode_rates(A: np.ndarray, W: np.ndarray) -> np.ndarray:
    """Spectral abscissae of A - l_k I for each non-zero Laplacian eigenvalue l_k."""
    ev = np.sort(np.real(np.linalg.eigvals(laplacian(W))))
    return np.array([spectral_abscissa(A - lk * np.eye(A.shape[0])) for lk in ev[1:]])
