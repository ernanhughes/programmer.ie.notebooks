"""Multi-level externality (public-bad) game (E09, F15).

Each actor class k chooses an acceleration intensity a_k in [0, 1].
    private payoff   U_k = b_k a_k - 0.5 kappa a_k^2 - theta_k (h_k a_k + Lambda_k P(a))
    social welfare   W   = sum_k (b_k a_k - 0.5 kappa a_k^2) - sum_k h_k a_k - Lambda P(a)
    catastrophe probability P(a) = 1 - exp(-eta sum_k a_k)
where b_k is the CAPTURED benefit, h_k the diffuse harm generated per unit of acceleration,
theta_k the fraction of the harms an actor internalises, Lambda the societal catastrophe loss
and Lambda_k = s_k Lambda the actor's own share of that loss.

All parameter values are illustrative. The model shows a mechanism (wedge between private and
social optima driven by 1 - theta), not a calibrated estimate of any real actor's incentives.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List

import numpy as np
from scipy.optimize import minimize


@dataclass
class Actor:
    name: str
    b: float       # captured benefit per unit acceleration
    h: float       # diffuse harm per unit acceleration
    theta: float   # internalised fraction of harms
    loss_share: float  # share of catastrophe loss borne


DEFAULT_ACTORS: List[Actor] = [
    Actor("governments", b=1.0, h=0.4, theta=0.5, loss_share=0.25),
    Actor("ai_companies", b=2.0, h=0.8, theta=0.1, loss_share=0.02),
    Actor("employers", b=1.2, h=0.6, theta=0.15, loss_share=0.05),
    Actor("research_orgs", b=0.8, h=0.2, theta=0.3, loss_share=0.02),
    Actor("investors", b=1.5, h=0.3, theta=0.05, loss_share=0.03),
    Actor("infrastructure_owners", b=1.3, h=0.5, theta=0.1, loss_share=0.03),
    Actor("citizens", b=0.3, h=0.1, theta=1.0, loss_share=0.60),
]


@dataclass
class ExternalityParams:
    kappa: float = 2.0
    eta: float = 0.15
    Lambda: float = 20.0


def catastrophe_prob(a: np.ndarray, eta: float) -> float:
    return float(1 - np.exp(-eta * np.sum(a)))


def social_welfare(a: np.ndarray, actors: List[Actor], prm: ExternalityParams) -> float:
    b = np.array([x.b for x in actors])
    h = np.array([x.h for x in actors])
    return float(np.sum(b * a - 0.5 * prm.kappa * a ** 2) - np.sum(h * a) - prm.Lambda * catastrophe_prob(a, prm.eta))


def private_payoff(k: int, a: np.ndarray, actors: List[Actor], prm: ExternalityParams) -> float:
    x = actors[k]
    return x.b * a[k] - 0.5 * prm.kappa * a[k] ** 2 - x.theta * (x.h * a[k] + x.loss_share * prm.Lambda * catastrophe_prob(a, prm.eta))


def nash_equilibrium(actors: List[Actor], prm: ExternalityParams, iters: int = 500, tol: float = 1e-12) -> np.ndarray:
    """Best-response iteration. Each actor's payoff is strictly concave in its own action, so the
    best response solves b - kappa a - theta h - theta s Lambda eta exp(-eta sum a) = 0 on [0,1]."""
    n = len(actors)
    a = np.zeros(n)
    for _ in range(iters):
        old = a.copy()
        for k, x in enumerate(actors):
            others = a.sum() - a[k]
            lo, hi = 0.0, 1.0

            def foc(ak):
                return x.b - prm.kappa * ak - x.theta * (x.h + x.loss_share * prm.Lambda * prm.eta * np.exp(-prm.eta * (others + ak)))
            if foc(0.0) <= 0:
                a[k] = 0.0
            elif foc(1.0) >= 0:
                a[k] = 1.0
            else:
                for _ in range(80):
                    mid = 0.5 * (lo + hi)
                    if foc(mid) > 0:
                        lo = mid
                    else:
                        hi = mid
                a[k] = 0.5 * (lo + hi)
        if np.max(np.abs(a - old)) < tol:
            break
    return a


def social_optimum(actors: List[Actor], prm: ExternalityParams) -> np.ndarray:
    n = len(actors)
    best = None
    for x0 in (0.0, 0.3, 0.7, 1.0):  # multistart: W need not be concave for all parameter values
        res = minimize(lambda a: -social_welfare(a, actors, prm), x0=np.full(n, x0), bounds=[(0, 1)] * n, method="L-BFGS-B")
        if best is None or res.fun < best.fun:
            best = res
    return best.x


def with_internalisation(actors: List[Actor], theta: float) -> List[Actor]:
    """Set every actor's internalised fraction to `theta` (citizens keep theta = 1)."""
    return [Actor(x.name, x.b, x.h, (1.0 if x.name == "citizens" else theta), x.loss_share) for x in actors]


def welfare_distribution(a: np.ndarray, actors: List[Actor], prm: ExternalityParams, n_draws: int, seed: int,
                         sigma: float = 0.3) -> Dict[str, float]:
    """Monte Carlo over multiplicative uncertainty in b and h and over the catastrophe event.

    Reports mean welfare, P(catastrophe) and CVaR at 5% (mean of the worst 5% outcomes).
    """
    rng = np.random.default_rng(seed)
    b = np.array([x.b for x in actors])
    h = np.array([x.h for x in actors])
    P = catastrophe_prob(a, prm.eta)
    eb = rng.lognormal(-0.5 * sigma ** 2, sigma, size=(n_draws, len(actors)))
    eh = rng.lognormal(-0.5 * sigma ** 2, sigma, size=(n_draws, len(actors)))
    det = (b * eb * a - 0.5 * prm.kappa * a ** 2).sum(1) - (h * eh * a).sum(1)
    cat = rng.random(n_draws) < P
    w = det - prm.Lambda * cat
    q = np.quantile(w, 0.05)
    return {"mean": float(w.mean()), "sd": float(w.std(ddof=1)), "p_catastrophe": P,
            "cvar_5": float(w[w <= q].mean()), "q05": float(q)}
