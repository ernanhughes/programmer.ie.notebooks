"""Continuous streams of exclusive technological advantage (E02-E04).

Advantage flow:   dv/dt = (gamma - lam) v,   v(0) = v0
    v0     advantage flow, utility units per month
    lam    diffusion rate, 1/month          (lam = ln 2 / half-life)
    gamma  exclusive recursive compounding rate, 1/month
    r      continuous discount rate, 1/month

Discounted cumulative advantage over horizon H (months):
    F_H = int_0^H v0 exp((gamma - lam - r) t) dt = v0 (exp(kH) - 1) / k,   k = gamma - lam - r
    F_H = v0 H when k = 0.
Infinite horizon (valid only when gamma < lam + r):
    F = v0 / (lam + r - gamma)

Mathematical divergence of F (gamma >= lam + r) means the reduced-form model has no finite
infinite-horizon value. It does NOT mean real-world value is infinite; it means the linear
specification has left its domain of validity and saturation or finite horizons must be modelled.
"""
from __future__ import annotations

import math
from typing import Optional

import numpy as np

LN2 = math.log(2.0)


def rate_from_half_life(half_life: float) -> float:
    if half_life <= 0:
        raise ValueError("half-life must be positive")
    return LN2 / half_life


def half_life_from_rate(rate: float) -> float:
    if rate <= 0:
        raise ValueError("rate must be positive for a half-life")
    return LN2 / rate


def advantage_flow(t, v0: float, lam: float, gamma: float = 0.0):
    """v(t) = v0 exp((gamma - lam) t)."""
    return v0 * np.exp((gamma - lam) * np.asarray(t, dtype=float))


def net_rate(lam: float, gamma: float) -> float:
    return gamma - lam


def regime(lam: float, gamma: float, r: float, tol: float = 1e-12) -> str:
    """Classify the advantage regime.

    'diffusion_dominant'  gamma < lam            (advantage decays)
    'persistent'          gamma == lam           (advantage constant)
    'compounding_dominant' lam < gamma < lam + r (advantage grows but PV converges)
    'divergent'           gamma >= lam + r       (infinite-horizon PV undefined)
    """
    if gamma >= lam + r - tol:
        return "divergent"
    if abs(gamma - lam) <= tol:
        return "persistent"
    if gamma < lam:
        return "diffusion_dominant"
    return "compounding_dominant"


def _expm1_over_k(k: float, H: float) -> float:
    """(exp(kH) - 1)/k computed stably; equals H at k = 0."""
    if abs(k * H) < 1e-8:
        # series: H + k H^2/2 + k^2 H^3/6
        return H + k * H * H / 2.0 + k * k * H ** 3 / 6.0
    return math.expm1(k * H) / k


def finite_horizon_value(v0: float, lam: float, gamma: float, r: float, H: float) -> float:
    """F_H = int_0^H v0 e^{(gamma-lam-r)t} dt (discounted when r > 0, undiscounted when r = 0)."""
    if H < 0:
        raise ValueError("H must be non-negative")
    k = gamma - lam - r
    val = v0 * _expm1_over_k(k, H)
    if not math.isfinite(val):
        raise OverflowError("finite-horizon value overflowed")
    return val


def infinite_horizon_value(v0: float, lam: float, gamma: float, r: float) -> Optional[float]:
    """F = v0/(lam + r - gamma) if gamma < lam + r, else None (model divergence)."""
    denom = lam + r - gamma
    if denom <= 0:
        return None
    return v0 / denom


def doubling_or_half_life(lam: float, gamma: float):
    """Return ('half_life', T), ('doubling_time', T) or ('constant', inf) for the net rate."""
    g = gamma - lam
    if abs(g) < 1e-15:
        return ("constant", math.inf)
    if g < 0:
        return ("half_life", LN2 / (-g))
    return ("doubling_time", LN2 / g)


def modified_rand_margin(x: float, F: Optional[float], c: float) -> float:
    """(0.5 - x) F - c : the RAND acceleration margin with F replacing the terminal prize gap A-B."""
    if F is None:
        return math.inf
    return (0.5 - x) * F - c


def lag_rectangle_value(v0: float, lag: float, r: float) -> float:
    """PV of a constant advantage v0 that lasts exactly `lag` months then vanishes (constant-lag replication).

    Used to show that a frontier *lag* is not a diffusion *half-life*: a rectangle of length L and an
    exponential with half-life L have different present values.
    """
    if r == 0:
        return v0 * lag
    return v0 * (-math.expm1(-r * lag)) / r


def equivalent_diffusion_rate_for_lag(lag: float, r: float) -> float:
    """lam such that v0/(lam + r) equals the PV of a lag-rectangle of length `lag` (gamma = 0)."""
    if r == 0:
        return 1.0 / lag
    pv_per_unit = (-math.expm1(-r * lag)) / r
    return 1.0 / pv_per_unit - r
