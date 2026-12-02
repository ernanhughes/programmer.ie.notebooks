"""Repeated strategic games (E05, E06).

Stage game: symmetric 2x2 with payoffs R, S, T, P (C = Baseline / restraint, D = Accelerate).

Grim trigger, perfect monitoring, common discount factor delta per round:
    U_C = R / (1 - delta)
    U_D = T + delta P / (1 - delta)
    cooperation sustainable iff delta >= (T - R)/(T - P) = q/(q + p),  q = T-R, p = R-P.

Hybrid (diffusion-adjusted RAND) stage game, per round of length tau months:
    q = T - R = (0.5 - x) F - c
    p = R - P = c                    (exact in the RAND structure: R - P = c)
    delta* = q / (q + p) = 1 - c / ((0.5 - x) F)          when q > 0
where F is the present value, at the moment of the round's decision, of the exclusive advantage
stream CAUSED by that round's acceleration. Under linear advantage dynamics, streams caused in
different rounds superpose, so attributing each stream's PV to the round that caused it is exact
and involves no double counting (verified numerically in `simulate_linear_lead_accounting`).
The per-round discount factor combines time preference and continuation probability:
    delta = rho * exp(-r * tau).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Sequence, Tuple

import numpy as np

from .rand_model import StagePayoffs


# ----------------------------------------------------------------------------- thresholds

def grim_trigger_values(p: StagePayoffs, delta: float) -> Tuple[float, float]:
    if not 0 <= delta < 1:
        raise ValueError("delta must lie in [0, 1)")
    U_C = p.R / (1 - delta)
    U_D = p.T + delta * p.P / (1 - delta)
    return U_C, U_D


def cooperation_threshold(p: StagePayoffs) -> float:
    """delta* = (T - R)/(T - P). Returns 0 if T <= R (restraint already a best reply to restraint)
    and inf if R <= P (mutual restraint is not better than mutual defection: no trigger can help)."""
    q = p.T - p.R
    pp = p.R - p.P
    if pp <= 0:
        return math.inf
    if q <= 0:
        return 0.0
    return q / (q + pp)


def threshold_from_qp(q: float, p: float) -> float:
    if p <= 0:
        return math.inf
    if q <= 0:
        return 0.0
    return q / (q + p)


def hybrid_stage(x: float, F: Optional[float], c: float) -> StagePayoffs:
    """Stage payoffs normalised so R = 0 for the diffusion-adjusted RAND game.

    T - R = (0.5-x)F - c, R - P = c, P - S = (0.5-x)F, mirroring RAND with A - B -> F.
    F = None encodes model divergence (gamma >= lam + r) and yields T = +inf.
    """
    gain = math.inf if F is None else (0.5 - x) * F
    return StagePayoffs(R=0.0, S=-c - gain, T=gain - c, P=-c)


def hybrid_threshold(x: float, F: Optional[float], c: float) -> float:
    if F is None:
        return 1.0  # limit as F -> infinity
    q = (0.5 - x) * F - c
    return threshold_from_qp(q, c)


def discount_factor(r: float, tau: float, rho: float = 1.0) -> float:
    """Per-round discount factor combining time preference over a round of length tau and continuation probability rho."""
    return rho * math.exp(-r * tau)


# ----------------------------------------------------------------------------- finite horizons

def finite_horizon_spe_actions(p: StagePayoffs, n_rounds: int) -> List[str]:
    """Backward induction in a finitely repeated symmetric game with a known last round.

    If D is strictly dominant in the stage game, the unique SPE is D in every round.
    If the stage game has a unique Nash equilibrium (C,C) (harmony), C in every round.
    Stag hunt (two symmetric pure equilibria): repeating the payoff-dominant stage equilibrium
    (C,C) is one SPE (repeating (D,D) is another); we return the payoff-dominant path.
    Chicken (no symmetric pure stage equilibrium): raise, because the SPE involves asymmetric or
    mixed play that this helper does not compute.
    """
    d_dominant = p.T > p.R and p.P > p.S
    c_dominant = p.R > p.T and p.S > p.P
    if d_dominant:
        return ["D"] * n_rounds
    if c_dominant:
        return ["C"] * n_rounds
    if p.R > p.T and p.P > p.S:  # stag hunt
        return ["C"] * n_rounds
    raise ValueError("no symmetric pure stage equilibrium (e.g. chicken); finite-horizon SPE not computed")


# ----------------------------------------------------------------------------- imperfect monitoring

def noisy_grim_values(p: StagePayoffs, delta: float, detect: float, false_alarm: float) -> Tuple[float, float]:
    """Grim trigger with imperfect public signals.

    A round's signal reads 'defection' with probability `detect` if someone defected and with
    probability `false_alarm` if both cooperated; once the signal reads 'defection', both revert
    to permanent mutual acceleration (value P/(1-delta)).

    V_C = R + delta[(1-f) V_C + f V_P]
    V_D = T + delta[(1-d) V_C + d V_P]   (one-shot deviation, then continuation as per signal)
    """
    VP = p.P / (1 - delta)
    VC = (p.R + delta * false_alarm * VP) / (1 - delta * (1 - false_alarm))
    VD = p.T + delta * ((1 - detect) * VC + detect * VP)
    return VC, VD


def noisy_grim_threshold(p: StagePayoffs, detect: float, false_alarm: float) -> float:
    """Smallest delta in [0,1) with V_C >= V_D, from the closed form
         delta (d - f) p / (1 - delta + delta f) >= q.
    Rearranged: delta [ (d - f) p + q (1 - f) ] >= q  ->  delta* = q / ((d - f) p + q (1 - f)).
    Returns inf when no delta < 1 works.
    """
    q = p.T - p.R
    pp = p.R - p.P
    if q <= 0:
        return 0.0
    denom = (detect - false_alarm) * pp + q * (1 - false_alarm)
    if denom <= 0:
        return math.inf
    d_star = q / denom
    return d_star if d_star < 1 else math.inf


def forgiving_values(p: StagePayoffs, delta: float, detect: float, false_alarm: float, k: int) -> Tuple[float, float]:
    """Exact values for a k-round public punishment (mutual acceleration for k rounds, then back
    to restraint) triggered by a 'defection' signal; false alarms also trigger punishments on the
    equilibrium path.
        W_k = P (1 - delta^k)/(1 - delta) + delta^k V_C
        V_C = R + delta[(1-f) V_C + f W_k]
        V_D = T + delta[(1-d) V_C + d W_k]      (one-shot deviation)
    """
    a = p.P * (1 - delta ** k) / (1 - delta)
    b = delta ** k
    # V_C = R + delta(1-f)V_C + delta f (a + b V_C)
    VC = (p.R + delta * false_alarm * a) / (1 - delta * (1 - false_alarm) - delta * false_alarm * b)
    Wk = a + b * VC
    VD = p.T + delta * ((1 - detect) * VC + detect * Wk)
    return VC, VD


def forgiving_k_min(p: StagePayoffs, delta: float, detect: float, false_alarm: float, k_max: int = 1000):
    """Shortest punishment length that makes restraint a best reply (V_C >= V_D), or None."""
    for k in range(1, k_max + 1):
        VC, VD = forgiving_values(p, delta, detect, false_alarm, k)
        if VC >= VD:
            return k
    return None


def expected_cooperation_duration(false_alarm: float) -> float:
    """Expected number of rounds before a false alarm ends cooperation under grim trigger."""
    if false_alarm <= 0:
        return math.inf
    return 1.0 / false_alarm


# ----------------------------------------------------------------------------- strategy tournament

Strategy = Callable[[List[str], List[str], np.random.Generator], str]


def s_all_d(my, other, rng):
    return "D"


def s_all_c(my, other, rng):
    return "C"


def s_grim(my, other, rng):
    return "D" if "D" in other else "C"


def s_tft(my, other, rng):
    return other[-1] if other else "C"


def make_gtft(generosity: float) -> Strategy:
    def s(my, other, rng):
        if not other or other[-1] == "C":
            return "C"
        return "C" if rng.random() < generosity else "D"
    s.__name__ = f"gtft_{generosity:.2f}"
    return s


def s_wsls(my, other, rng):
    """Win-stay lose-shift (Pavlov): cooperate iff both chose the same action last round."""
    if not my:
        return "C"
    return "C" if my[-1] == other[-1] else "D"


STRATEGIES: Dict[str, Strategy] = {
    "all_d": s_all_d,
    "all_c": s_all_c,
    "grim": s_grim,
    "tft": s_tft,
    "gtft_0.30": make_gtft(0.30),
    "wsls": s_wsls,
}


def play_match(s1: Strategy, s2: Strategy, p: StagePayoffs, delta: float, rng: np.random.Generator,
               error: float = 0.0, max_rounds: int = 2000) -> Tuple[float, float, float]:
    """Play one match with continuation probability `delta` (random horizon) and implementation error.

    Observed actions are the realised actions (perfect monitoring of realised play); `error` flips
    the intended action with that probability (trembling hand). Returns (payoff1, payoff2, coop_rate)
    as per-round averages.
    """
    h1: List[str] = []
    h2: List[str] = []
    tot1 = tot2 = 0.0
    n = 0
    table = {("C", "C"): (p.R, p.R), ("C", "D"): (p.S, p.T), ("D", "C"): (p.T, p.S), ("D", "D"): (p.P, p.P)}
    while True:
        a1 = s1(h1, h2, rng)
        a2 = s2(h2, h1, rng)
        if error > 0:
            if rng.random() < error:
                a1 = "D" if a1 == "C" else "C"
            if rng.random() < error:
                a2 = "D" if a2 == "C" else "C"
        u1, u2 = table[(a1, a2)]
        tot1 += u1
        tot2 += u2
        h1.append(a1)
        h2.append(a2)
        n += 1
        if n >= max_rounds or rng.random() > delta:
            break
    coop = (h1.count("C") + h2.count("C")) / (2 * n)
    return tot1 / n, tot2 / n, coop


def tournament(p: StagePayoffs, delta: float, error: float, n_matches: int, seed: int,
               strategies: Optional[Dict[str, Strategy]] = None) -> Dict[str, Dict[str, float]]:
    """Round-robin tournament; returns mean per-round payoff and cooperation rate for each pairing."""
    strategies = strategies or STRATEGIES
    rng = np.random.default_rng(seed)
    out: Dict[str, Dict[str, float]] = {}
    names = list(strategies)
    for i, a in enumerate(names):
        for b in names[i:]:
            res = np.array([play_match(strategies[a], strategies[b], p, delta, rng, error) for _ in range(n_matches)])
            out[f"{a}|{b}"] = {
                "payoff_a": float(res[:, 0].mean()),
                "payoff_b": float(res[:, 1].mean()),
                "coop_rate": float(res[:, 2].mean()),
                "coop_rate_sd": float(res[:, 2].std(ddof=1)) if n_matches > 1 else 0.0,
            }
    return out


# ----------------------------------------------------------------------------- state-dependent extension

def simulate_linear_lead_accounting(actions: Sequence[Tuple[str, str]], x: float, a: float, c_rate: float,
                                    lam: float, gamma: float, r: float, tau: float,
                                    tail_rounds: int = 2000) -> Dict[str, float]:
    """Check that the reduced-form stage accounting is exact under linear advantage dynamics.

    Explicit model (RAND-consistent): in every round some exclusive advantage of size a*tau
    (flow units) is created and goes to whoever is first. Under symmetric play each player is
    first with probability 0.5; if player i accelerates against a restrained rival, i is first
    with probability 1-x. Using expectations, player 1's exclusive-advantage stock v_1 jumps by
    (prob. player 1 is first) * a * tau, and then evolves as dv_1/dt = (gamma - lam) v_1.
    A risk cost c_rate*tau is charged to both whenever at least one accelerates.

    Player 1's explicit payoff is int e^{-rt} v_1(t) dt minus discounted risk costs, integrated
    exactly round by round. The reduced form instead books, at each round start, the PV of the
    stream created in that round, jump/(lam + r - gamma). Because the dynamics are linear the
    streams superpose and both totals agree (up to the truncated tail).
    """
    if gamma >= lam + r:
        raise ValueError("accounting check requires a convergent PV (gamma < lam + r)")
    n_rounds = len(actions)
    g = gamma - lam
    kk = g - r
    denom = lam + r - gamma
    v1 = 0.0
    explicit = 0.0
    reduced = 0.0
    for k in range(n_rounds + tail_rounds):
        disc0 = math.exp(-r * k * tau)
        if k < n_rounds:
            a1, a2 = actions[k]
            if a1 == "D" and a2 == "C":
                share = 1 - x
            elif a1 == "C" and a2 == "D":
                share = x
            else:
                share = 0.5
            jump = share * a * tau
            cost = c_rate * tau if (a1 == "D" or a2 == "D") else 0.0
            v1 += jump
            reduced += disc0 * (jump / denom - cost)
            explicit -= disc0 * cost
        explicit += disc0 * v1 * (math.expm1(kk * tau) / kk if abs(kk) > 1e-14 else tau)
        v1 *= math.exp(g * tau)
    return {"explicit": explicit, "reduced": reduced, "abs_error": abs(explicit - reduced),
            "rel_error": abs(explicit - reduced) / max(1e-12, abs(reduced))}


def state_dependent_deviation_gain(x: float, a: float, c_rate: float, lam: float, gamma_lead: float,
                                   gamma_lag: float, r: float, tau: float, cap: Optional[float] = None,
                                   horizon_rounds: int = 600, substeps: int = 50) -> Dict[str, float]:
    """One-shot deviation gain when compounding depends on who is ahead (nonlinear, state-dependent).

    The lead state G = v_1 - v_2 evolves as dG/dt = gamma(G) G - lam G with gamma = gamma_lead when
    the deviator is ahead (G > 0) and gamma_lag otherwise; an optional cap saturates |G| (logistic).
    After the deviation both players accelerate forever (grim trigger), which adds symmetric
    expected jumps and therefore no further change in G, but costs c_rate*tau per round.

    Returns the PV of the lead stream per unit of initial lead ("F multiplier"), to compare with
    the linear reduced-form multiplier 1/(lam + r - gamma).
    """
    if not 0 <= x < 0.5:
        raise ValueError("x must lie in [0, 0.5) for a positive deviation lead")
    if gamma_lead >= lam + r and cap is None:
        return {"F_multiplier": math.inf, "G_final": math.inf}
    G = (1 - x) * a * tau - x * a * tau  # expected lead created by one unilateral acceleration
    if cap is not None and abs(G) >= cap:
        raise ValueError("cap must exceed the initial lead")
    dt = tau / substeps
    pv = 0.0
    t = 0.0
    for _ in range(horizon_rounds * substeps):
        gam = gamma_lead if G > 0 else gamma_lag
        growth = gam * G * (1 - abs(G) / cap if cap else 1.0) - lam * G
        # forward-Euler step; PV accumulated as a left Riemann sum (truncated at horizon_rounds)
        pv += math.exp(-r * t) * G * dt
        G = G + growth * dt
        t += dt
        if not math.isfinite(G):
            return {"F_multiplier": math.inf, "G_final": G}
    return {"F_multiplier": pv / (a * tau * (1 - 2 * x)), "G_final": G}
