"""Governance mechanisms compared on the diffusion-adjusted repeated game (E11).

Baseline repeated game per decision round of length tau months:
    F      = v0_round / (lam + r - gamma)           (PV of the exclusive stream a round creates)
    q      = (1 - share) (0.5 - x) F - c_private
    p      = c_private                              (R - P: what mutual acceleration costs each side)
    delta  = exp(-(hazard + r) tau)   (per-month end hazard, so rho rescales with tau)
Monitoring: detection probability d and false-alarm probability f (grim trigger on public signals).
Mechanisms change one lever each:
    verification       d up, f down
    liability          expected fine fine_rate*tau*d per round of acceleration; by default it also
                       applies during mutual acceleration (a third-party regime keeps enforcing after
                       cooperation collapses); the variant with fine_persists=False lapses then
    compute_caps       gamma down by dgamma               (limits exclusive compounding)
    diffusion_mandates lam up (e.g. staged publication)   (shortens exclusivity)
    benefit_sharing    share of the captured gain transferred to the rival
    frequent_rounds    tau down (faster detect-and-respond cycles)
All values illustrative. The output is the comparative static: which levers move delta*
below the available delta, not an estimate of real policy effects.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, replace
from typing import Dict

from .rand_model import StagePayoffs
from .repeated_games import noisy_grim_threshold


@dataclass(frozen=True)
class GovParams:
    x: float = 0.2
    a: float = 40.0        # advantage flow created per month of unilateral acceleration (utility/month^2)
    tau: float = 3.0       # months per decision round
    lam: float = math.log(2) / 6
    gamma: float = 0.03
    r: float = 0.01
    hazard: float = 0.0171  # per-month probability rate that the interaction ends (rho = e^{-hazard*tau})
    c_rate: float = 25.0   # shared risk cost per month of acceleration
    detect: float = 0.7
    false_alarm: float = 0.05
    fine_rate: float = 0.0
    fine_persists: bool = True  # liability regime keeps fining acceleration after cooperation collapses
    share: float = 0.0


def evaluate(prm: GovParams) -> Dict[str, float]:
    v0 = prm.a * prm.tau
    c = prm.c_rate * prm.tau
    denom = prm.lam + prm.r - prm.gamma
    F = math.inf if denom <= 0 else v0 / denom
    fine = prm.fine_rate * prm.tau * prm.detect  # expected fine per round of detected acceleration
    gain = (1 - prm.share) * (0.5 - prm.x) * F
    P = -c - (fine if prm.fine_persists else 0.0)
    stage = StagePayoffs(R=0.0, S=-c - gain, T=gain - c - fine, P=P)
    q = stage.T - stage.R
    p = stage.R - stage.P
    delta = math.exp(-(prm.hazard + prm.r) * prm.tau)
    d_perfect = 0.0 if q <= 0 else q / (q + p)
    d_noisy = noisy_grim_threshold(stage, prm.detect, prm.false_alarm)
    return {"F": F, "q": q, "p": p, "delta": delta, "delta_star_perfect": d_perfect,
            "delta_star_noisy": d_noisy, "sustainable_noisy": delta >= d_noisy,
            "expected_coop_rounds": (1 / prm.false_alarm) if prm.false_alarm > 0 else math.inf}


def mechanisms(base: GovParams) -> Dict[str, GovParams]:
    return {
        "baseline": base,
        "verification": replace(base, detect=0.95, false_alarm=0.01),
        "liability": replace(base, fine_rate=40.0),
        "liability_lapses_after_collapse": replace(base, fine_rate=40.0, fine_persists=False),
        "compute_caps": replace(base, gamma=max(0.0, base.gamma - 0.03)),
        "diffusion_mandates": replace(base, lam=math.log(2) / 3),
        "benefit_sharing": replace(base, share=0.4),
        "frequent_rounds": replace(base, tau=1.0),
        "verification+diffusion": replace(base, detect=0.95, false_alarm=0.01, lam=math.log(2) / 3),
    }
