"""Nonlinear growth, resource constraints and innovation networks (E07, E10).

Single-stock model:   dK/dt = kappa K^(1+phi),  K(0) = K0 > 0
    phi < 0 : subexponential (polynomial) growth
    phi = 0 : exponential growth, K = K0 e^{kappa t}
    phi > 0 : finite-time divergence at t* = K0^(-phi)/(phi kappa) in the UNCONSTRAINED model
Closed form for phi != 0:  K(t) = [K0^(-phi) - phi kappa t]^(-1/phi)

Innovation network (our own specification, NOT a reproduction of Davidson et al. 2026, whose
equations we could not access; see research/evidence-ledger.md):
    dK_i/dt = b_i R_i prod_j K_j^(beta_ij) - mu_i K_i
Symmetric special case (identical sectors, K_i = K):  dK/dt = b R K^(sum_j beta_j) - mu K, which is
the single-stock model with 1 + phi = sum_j beta_j, so finite-time divergence iff sum_j beta_j > 1
(with constant R). For heterogeneous networks we test numerically whether divergence tracks the
spectral radius of the nonnegative exponent matrix exceeding one; this is a numerical
demonstration for this specification, not a theorem.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, Optional, Sequence

import numpy as np
from scipy.integrate import solve_ivp


# ----------------------------------------------------------------------------- single stock

def growth_regime(phi: float, tol: float = 1e-12) -> str:
    if phi > tol:
        return "superexponential"
    if phi < -tol:
        return "subexponential"
    return "exponential"


def closed_form_K(t, K0: float, kappa: float, phi: float):
    t = np.asarray(t, dtype=float)
    if abs(phi) < 1e-14:
        return K0 * np.exp(kappa * t)
    base = K0 ** (-phi) - phi * kappa * t
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(base > 0, base ** (-1.0 / phi), np.inf)
    return out


def divergence_time(K0: float, kappa: float, phi: float) -> float:
    """Formal blow-up time of the unconstrained model; inf when phi <= 0."""
    if phi <= 0:
        return math.inf
    return K0 ** (-phi) / (phi * kappa)


def integrate_single(K0: float, kappa: float, phi: float, t_end: float, n: int = 400,
                     rtol: float = 1e-10, atol: float = 1e-12, K_max: float = 1e12) -> Dict[str, np.ndarray]:
    """Numerically integrate dK/dt = kappa K^(1+phi), stopping (and reporting) at K_max."""
    def rhs(t, y):
        return [kappa * y[0] ** (1 + phi)]

    def blow(t, y):
        return y[0] - K_max
    blow.terminal = True
    t_eval = np.linspace(0, t_end, n)
    sol = solve_ivp(rhs, (0, t_end), [K0], t_eval=t_eval, rtol=rtol, atol=atol, events=blow, method="LSODA")
    return {"t": sol.t, "K": sol.y[0], "diverged": bool(sol.t_events[0].size), "t_stop": float(sol.t[-1])}


# ----------------------------------------------------------------------------- constrained variants

@dataclass
class Constraints:
    """Resource and institutional constraints applied to dK/dt = kappa K^(1+phi).

    saturation   K_cap: logistic factor (1 - K/K_cap)
    difficulty   phi_eff = phi - d_slope * ln(K/K0)   ('ideas get harder to find')
    depreciation mu: - mu K
    compute_cap  R_max: research input R = min(R0 * K^theta, R_max) multiplies kappa
    feedback_cap fb_max: the feedback multiplier K^phi is capped at fb_max (compute/energy-limited
                 feedback: beyond the crossover the model grows only exponentially)
    delay        tau_e: experimental delay, rhs uses K(t - tau_e) (method of steps on a grid)
    """

    K_cap: Optional[float] = None
    d_slope: float = 0.0
    mu: float = 0.0
    R_max: Optional[float] = None
    R0: float = 1.0
    theta: float = 0.0
    tau_e: float = 0.0
    fb_max: Optional[float] = None


def constrained_rhs(K: float, K0: float, kappa: float, phi: float, c: Constraints) -> float:
    K = max(K, 1e-300)
    phi_eff = phi - c.d_slope * math.log(K / K0) if c.d_slope else phi
    R = c.R0 * K ** c.theta
    if c.R_max is not None:
        R = min(R, c.R_max)
    fb = K ** phi_eff
    if c.fb_max is not None:
        fb = min(fb, c.fb_max)
    growth = kappa * R * K * fb
    if c.K_cap is not None:
        growth *= (1 - K / c.K_cap)
    return growth - c.mu * K


def integrate_constrained(K0: float, kappa: float, phi: float, t_end: float, c: Constraints,
                          dt: float = 0.01, K_max: float = 1e12) -> Dict[str, np.ndarray]:
    """Explicit RK4 on a fixed grid (needed for the delay term). Reports divergence rather than clipping."""
    n = int(round(t_end / dt)) + 1
    t = np.linspace(0, t_end, n)
    K = np.full(n, np.nan)
    K[0] = K0
    lag = int(round(c.tau_e / dt)) if c.tau_e > 0 else 0
    diverged = False

    def delayed(i):
        return K[i - lag] if (lag and i - lag >= 0) else (K0 if lag else K[i])

    for i in range(n - 1):
        if lag:
            # delay: research output at t depends on knowledge available at t - tau_e
            f = constrained_rhs(delayed(i), K0, kappa, phi, c)
            K[i + 1] = K[i] + dt * f
        else:
            k1 = constrained_rhs(K[i], K0, kappa, phi, c)
            k2 = constrained_rhs(K[i] + 0.5 * dt * k1, K0, kappa, phi, c)
            k3 = constrained_rhs(K[i] + 0.5 * dt * k2, K0, kappa, phi, c)
            k4 = constrained_rhs(K[i] + dt * k3, K0, kappa, phi, c)
            K[i + 1] = K[i] + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        if not math.isfinite(K[i + 1]) or K[i + 1] > K_max:
            diverged = True
            K[i + 1:] = np.nan
            break
        if K[i + 1] < 0:
            raise FloatingPointError("negative knowledge stock: step too large or misspecified model")
    return {"t": t, "K": K, "diverged": diverged}


def local_growth_exponent(t: np.ndarray, K: np.ndarray) -> np.ndarray:
    """Empirical 'phi' diagnostic: d ln(g)/d ln(K) where g = d ln K/dt. Equals phi for the pure model."""
    mask = np.isfinite(K) & (K > 0)
    t, K = t[mask], K[mask]
    lnK = np.log(K)
    g = np.gradient(lnK, t)
    with np.errstate(divide="ignore", invalid="ignore"):
        e = np.gradient(np.log(np.abs(g)), lnK)
    # undefined where growth has stalled (g -> 0) or K barely moves: report NaN rather than noise
    bad = (np.abs(g) < 1e-6) | (np.abs(np.gradient(lnK)) < 1e-9)
    e[bad] = np.nan
    return e


# ----------------------------------------------------------------------------- innovation network

SECTORS = ["algorithms", "software", "research_productivity", "evaluation", "hardware", "deployment"]


def network_rhs_log(k: np.ndarray, b: np.ndarray, R: np.ndarray, beta: np.ndarray, mu: np.ndarray) -> np.ndarray:
    """Dynamics in log space, k_i = ln K_i:  dk_i/dt = b_i R_i exp(sum_j beta_ij k_j - k_i) - mu_i."""
    # the exponent is capped only to keep the solver's trial steps finite; trajectories are stopped by
    # the K_max event long before the cap binds, so it never alters a reported solution
    return b * R * np.exp(np.minimum(beta @ k - k, 600.0)) - mu


def integrate_network(K0: np.ndarray, b: np.ndarray, R: np.ndarray, beta: np.ndarray, mu: np.ndarray,
                      t_end: float, K_max: float = 1e30, n: int = 400) -> Dict[str, np.ndarray]:
    """Integrate in log space. Divergence is reported (never clipped) as the first time any stock
    exceeds K_max, or the time at which the solver can no longer advance (finite-time blow-up)."""
    k0 = np.log(K0)
    lnmax = math.log(K_max)

    def rhs(t, k):
        return network_rhs_log(k, b, R, beta, mu)

    def blow(t, k):
        return lnmax - np.max(k)
    blow.terminal = True
    t_eval = np.linspace(0, t_end, n)
    try:
        sol = solve_ivp(rhs, (0, t_end), k0, t_eval=t_eval, rtol=1e-9, atol=1e-11, events=blow, method="LSODA")
        ok_event = True
    except ValueError:
        # event root-finding failed on a near-singular step; fall back to event-free integration
        sol = solve_ivp(rhs, (0, t_end), k0, t_eval=t_eval, rtol=1e-9, atol=1e-11, method="LSODA")
        ok_event = False
    y = sol.y
    diverged, t_stop = False, math.inf
    if ok_event and sol.t_events[0].size:
        diverged, t_stop = True, float(sol.t_events[0][0])
    else:
        over = np.where(np.max(y, axis=0) >= lnmax)[0] if y.size else np.array([], int)
        if over.size:
            diverged, t_stop = True, float(sol.t[over[0]])
        elif not sol.success:
            diverged, t_stop = True, float(sol.t[-1]) if sol.t.size else 0.0
    return {"t": sol.t, "K": np.exp(np.minimum(y, 700)), "diverged": diverged, "t_stop": t_stop,
            "solver_message": sol.message}


def spectral_radius(M: np.ndarray) -> float:
    return float(np.max(np.abs(np.linalg.eigvals(M))))


def default_network(scale: float = 1.0) -> Dict[str, np.ndarray]:
    """Illustrative 6-sector feedback network. beta_ij = contribution of sector j's knowledge to i's research.

    Values are illustrative, chosen so that individual sectors have diminishing returns (beta_ii < 1)
    while cross-sector feedback can push the spectral radius above one when `scale` is large.
    """
    base = np.array([
        # alg  sw   rp   eval hw   dep
        [0.30, 0.15, 0.15, 0.10, 0.10, 0.00],  # algorithms
        [0.15, 0.30, 0.15, 0.05, 0.00, 0.05],  # software
        [0.10, 0.15, 0.30, 0.10, 0.05, 0.00],  # research productivity
        [0.10, 0.10, 0.10, 0.30, 0.00, 0.00],  # evaluation
        [0.05, 0.10, 0.05, 0.00, 0.30, 0.00],  # hardware
        [0.05, 0.15, 0.00, 0.05, 0.10, 0.30],  # deployment
    ])
    return {"beta": scale * base, "b": np.full(6, 0.05), "R": np.ones(6), "mu": np.zeros(6), "K0": np.ones(6)}
