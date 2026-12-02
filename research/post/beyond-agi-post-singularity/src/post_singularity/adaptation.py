"""Societal adaptation gap (E12, F16).

    G(t) = T(t) - S(t)
    dS/dt = eta [T - S]_+ + beta_ai I_S(t)
T is a normalised index of technological transformation; S a comparably normalised index of
institutional preparedness. Both are conceptual indices, not measurements. I_S is AI-assisted
institutional capacity (here I_S = T, optionally capped by a resource ceiling), so AI can help
close the gap it creates.

Welfare proxy (illustrative): W = int_0^H e^{-r t} [ T(t) - omega * max(G(t), 0)^2 ] dt.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, Optional

import numpy as np


def T_trajectory(kind: str, t: np.ndarray, g: float = 0.05, phi: float = 0.3, cap: float = 50.0) -> np.ndarray:
    """Technological transformation paths used across E12/E14 (all start at T(0) = 1)."""
    if kind == "linear":
        return 1 + g * t
    if kind == "exponential":
        return np.exp(g * t)
    if kind == "superexponential_capped":
        # superexponential pre-saturation, logistic ceiling `cap`
        T = np.empty_like(t)
        T[0] = 1.0
        dt = t[1] - t[0]
        for i in range(len(t) - 1):
            T[i + 1] = T[i] + dt * g * T[i] ** (1 + phi) * (1 - T[i] / cap)
        return T
    raise ValueError(kind)


@dataclass
class AdaptParams:
    eta: float = 0.05          # institutional catch-up rate (1/month)
    beta_ai: float = 0.0       # AI assistance to adaptation
    ai_cap: Optional[float] = None  # resource ceiling on AI-assisted capacity
    omega: float = 0.02        # welfare penalty weight on squared gap
    r: float = 0.01


def simulate_adaptation(t: np.ndarray, T: np.ndarray, prm: AdaptParams, S0: float = 1.0) -> Dict[str, np.ndarray]:
    S = np.empty_like(T)
    S[0] = S0
    dt = t[1] - t[0]
    for i in range(len(t) - 1):
        I = T[i] if prm.ai_cap is None else min(T[i], prm.ai_cap)
        # explicit Euler; S is not allowed to overshoot T through the gap term (the [.]_+ removes it),
        # but AI assistance can push S above T, which is permitted (preparedness ahead of technology).
        S[i + 1] = S[i] + dt * (prm.eta * max(T[i] - S[i], 0.0) + prm.beta_ai * I)
    G = T - S
    W = float(np.trapezoid(np.exp(-prm.r * t) * (T - prm.omega * np.maximum(G, 0) ** 2), t))
    return {"S": S, "G": G, "max_gap": float(G.max()), "welfare": W,
            "time_to_peak_gap": float(t[int(np.argmax(G))])}


def sector_adaptation(t: np.ndarray, T: np.ndarray, etas: Dict[str, float], prm: AdaptParams) -> Dict[str, Dict]:
    out = {}
    for name, eta in etas.items():
        p = AdaptParams(eta=eta, beta_ai=prm.beta_ai, ai_cap=prm.ai_cap, omega=prm.omega, r=prm.r)
        out[name] = simulate_adaptation(t, T, p)
    return out
