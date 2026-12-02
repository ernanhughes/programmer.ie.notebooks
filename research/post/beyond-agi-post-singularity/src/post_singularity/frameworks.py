"""Comparative frameworks B1-B4 under comparable assumptions (E14, F04, F17).

Two competitors with capability (leadership) scores L_1, L_2, monthly time steps, common base
growth g, common noise sigma, common diffusion rate d unless a framework changes it.

B1 terminal race          : a capability threshold K_star exists. Before it, continuous growth
                            with diffusion d. The first to cross gains a decisive advantage:
                            its growth rises by dg_win and diffusion to the rival stops.
B2 continuous competition : no threshold, no exclusive compounding; diffusion d throughout.
B3 recursive ecosystem    : no threshold; leader-biased compounding g_i = g + gamma (2 p_i - 1)
                            plus diffusion d.
B4 constrained recursive  : B3 plus a shared physical bottleneck (logistic factor 1 - Q/Q_cap on
                            growth) and institutional adaptation tracking aggregate capability.

Incentive to accelerate (per decision round) is reported with the diffusion-adjusted RAND margin
q = (0.5 - x) F - c where F is the PV of the exclusive advantage the round would create:
    B1: F = Prize * exp(-r * time_to_threshold)    (terminal prize, discounted)
    B2: F = v0 / (lam + r)
    B3: F = v0 / (lam + r - gamma_eff), gamma_eff = gamma (or divergent)
    B4: F = v0 / (lam + r - gamma_eff * (1 - Q/Q_cap))
Parameters are illustrative and shared; what matters is the qualitative signature of each
framework, especially the dynamics of the frontier gap.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Dict

import numpy as np

from .adaptation import AdaptParams


@dataclass
class FrameworkParams:
    months: int = 120
    dt: float = 0.25
    g: float = 0.03
    sigma: float = 0.02
    d: float = 0.03
    gamma: float = 0.05
    K_star: float = 12.0
    dg_win: float = 0.04
    Q_cap: float = 40.0
    L0: tuple = (1.05, 1.0)
    # incentive parameters
    x: float = 0.2
    c: float = 30.0
    v0: float = 10.0
    lam: float = math.log(2) / 6
    r: float = 0.01
    prize: float = 2000.0
    eta_adapt: float = 0.05


def simulate(framework: str, prm: FrameworkParams, seed: int) -> Dict[str, np.ndarray]:
    rng = np.random.default_rng(seed)
    n = int(prm.months / prm.dt) + 1
    t = np.linspace(0, prm.months, n)
    L = np.zeros((n, 2))
    L[0] = prm.L0
    S = np.zeros(n)
    S[0] = L[0].sum()
    crossed = None
    winner = None
    q = np.zeros(n)
    for i in range(n - 1):
        L1, L2 = L[i]
        Q = L1 + L2
        p1 = L1 / Q
        g1 = g2 = prm.g
        d = prm.d
        sat = 1.0
        if framework in ("B3", "B4"):
            g1 = prm.g + prm.gamma * (2 * p1 - 1)
            g2 = prm.g + prm.gamma * (1 - 2 * p1)
        if framework == "B4":
            sat = max(0.0, 1 - Q / prm.Q_cap)
        if framework == "B1":
            if crossed is None and max(L1, L2) >= prm.K_star:
                crossed = t[i]
                winner = 0 if L1 >= L2 else 1
            if crossed is not None:
                d = 0.0
                if winner == 0:
                    g1 += prm.dg_win
                else:
                    g2 += prm.dg_win
        dW = rng.normal(0, math.sqrt(prm.dt), 2)
        dL1 = (g1 * L1 * sat + d * (L2 - L1)) * prm.dt + prm.sigma * L1 * dW[0]
        dL2 = (g2 * L2 * sat + d * (L1 - L2)) * prm.dt + prm.sigma * L2 * dW[1]
        L[i + 1] = np.maximum([L1 + dL1, L2 + dL2], 1e-9)
        S[i + 1] = S[i] + prm.dt * prm.eta_adapt * max(Q - S[i], 0.0)
        # incentive margin at this time
        q[i] = incentive_margin(framework, prm, L[i], crossed is not None, sat)
    sat_end = max(0.0, 1 - L[-1].sum() / prm.Q_cap) if framework == "B4" else 1.0
    q[-1] = incentive_margin(framework, prm, L[-1], crossed is not None, sat_end)
    Q = L.sum(1)
    p = L[:, 0] / Q
    return {"t": t, "L": L, "Q": Q, "p": p, "H": p ** 2 + (1 - p) ** 2,
            "rel_gap": (L[:, 0] - L[:, 1]) / Q, "q": q, "S": S, "adapt_gap": Q - S,
            "crossed_at": crossed if crossed is not None else math.nan}


def incentive_margin(framework: str, prm: FrameworkParams, L: np.ndarray, crossed: bool, sat: float) -> float:
    if framework == "B1":
        if crossed:
            return -prm.c  # prize already allocated: nothing left to race for
        lead = max(L)
        growth = prm.g + 1e-9
        ttt = max(0.0, math.log(prm.K_star / lead) / growth)
        F = prm.prize * math.exp(-prm.r * ttt)
    elif framework == "B2":
        F = prm.v0 / (prm.lam + prm.r)
    else:
        gam = prm.gamma * (sat if framework == "B4" else 1.0)
        denom = prm.lam + prm.r - gam
        F = math.inf if denom <= 0 else prm.v0 / denom
    return (0.5 - prm.x) * F - prm.c


def ensemble(framework: str, prm: FrameworkParams, n_runs: int, seed: int) -> Dict[str, np.ndarray]:
    runs = [simulate(framework, prm, seed + k) for k in range(n_runs)]
    for r_ in runs:
        r_["abs_rel_gap"] = np.abs(r_["rel_gap"])
    keys = ["rel_gap", "abs_rel_gap", "H", "q", "Q", "adapt_gap"]
    out = {"t": runs[0]["t"]}
    for k in keys:
        arr = np.stack([r[k] for r in runs])
        out[k + "_mean"] = arr.mean(0)
        out[k + "_q10"] = np.quantile(arr, 0.10, axis=0)
        out[k + "_q90"] = np.quantile(arr, 0.90, axis=0)
        out[k + "_final"] = arr[:, -1]
    out["abs_rel_gap_final"] = np.abs(np.stack([r["rel_gap"] for r in runs])[:, -1])
    out["crossed_at"] = np.array([r["crossed_at"] for r in runs])
    return out
