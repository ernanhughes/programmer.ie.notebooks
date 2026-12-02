"""Faithful reproduction of the Abraham, Kavner and Moon (RAND RR-A4245-1, 2025) AGI race game.

Variables (as defined in the RAND appendix):
    A > 0   payoff to the first mover
    B > 0   payoff to the second mover
    x       probability that a Baseline country is first mover when the other Accelerates
    c > 0   shared catastrophic / systemic risk cost, incurred by BOTH countries when at
            least one country accelerates

Expected-payoff matrix (row player = Country 1):

                      C2 Baseline                C2 Accelerated
    C1 Baseline       0.5A+0.5B                  xA+(1-x)B-c
    C1 Accelerated    (1-x)A+xB-c                0.5A+0.5B-c

In conventional notation for a symmetric 2x2 game with Baseline = Cooperate (C) and
Accelerate = Defect (D):

    R = U(C,C) = 0.5(A+B)
    S = U(C,D) = xA+(1-x)B-c
    T = U(D,C) = (1-x)A+xB-c
    P = U(D,D) = 0.5(A+B)-c

Exact identities (verified symbolically in tests/mathematical):
    T-R = (0.5-x)(A-B) - c
    R-P = c
    P-S = (0.5-x)(A-B)
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict


@dataclass(frozen=True)
class StagePayoffs:
    """Symmetric 2x2 stage game, row player's payoffs."""

    R: float  # mutual cooperation (both Baseline)
    S: float  # sucker (Baseline vs Accelerate)
    T: float  # temptation (Accelerate vs Baseline)
    P: float  # mutual defection (both Accelerate)

    def as_dict(self) -> Dict[str, float]:
        return {"R": self.R, "S": self.S, "T": self.T, "P": self.P}


def rand_payoffs(A: float, B: float, x: float, c: float) -> StagePayoffs:
    """Expected stage payoffs of the RAND game for the row player."""
    R = 0.5 * A + 0.5 * B
    S = x * A + (1.0 - x) * B - c
    T = (1.0 - x) * A + x * B - c
    P = 0.5 * A + 0.5 * B - c
    return StagePayoffs(R=R, S=S, T=T, P=P)


def payoff_matrix(A: float, B: float, x: float, c: float):
    """Full bimatrix {(a1,a2): (u1,u2)} with actions 'B' (Baseline) and 'A' (Accelerated)."""
    p = rand_payoffs(A, B, x, c)
    return {
        ("B", "B"): (p.R, p.R),
        ("B", "A"): (p.S, p.T),
        ("A", "B"): (p.T, p.S),
        ("A", "A"): (p.P, p.P),
    }


def acceleration_margin(A: float, B: float, x: float, c: float) -> float:
    """T - R = (0.5-x)(A-B) - c. Positive => unilateral acceleration beats mutual restraint."""
    return (0.5 - x) * (A - B) - c


def classify_symmetric_2x2(p: StagePayoffs, tol: float = 1e-12) -> str:
    """Classify a symmetric 2x2 game from the full payoff ordering, not from one inequality.

    Returns one of: 'prisoners_dilemma', 'stag_hunt', 'chicken', 'harmony', 'deadlock',
    or 'degenerate' when a tie at tolerance prevents a strict classification.

    Definitions (row player, C = Baseline, D = Accelerate):
        prisoners_dilemma : T > R > P > S
        stag_hunt         : R > T and P > S  (two pure equilibria, CC payoff-dominant;
                            RAND calls this case a 'coordination game')
        chicken           : T > R and S > P
        harmony           : R > T and S > P  (C strictly dominant; RAND's 'Pareto-optimal game')
        deadlock          : T > R, P > S and P > R (D dominant and DD preferred to CC)
    """
    R, S, T, P = p.R, p.S, p.T, p.P
    vals = [R, S, T, P]
    for i in range(4):
        for j in range(i + 1, 4):
            if abs(vals[i] - vals[j]) <= tol:
                return "degenerate"
    if T > R and P > S:
        return "prisoners_dilemma" if R > P else "deadlock"
    if R > T and P > S:
        return "stag_hunt"
    if T > R and S > P:
        return "chicken"
    if R > T and S > P:
        return "harmony"
    return "degenerate"  # pragma: no cover - unreachable for strict orderings


def pure_nash_equilibria(A: float, B: float, x: float, c: float, tol: float = 1e-12):
    """Enumerate pure-strategy Nash equilibria of the RAND bimatrix."""
    m = payoff_matrix(A, B, x, c)
    acts = ("B", "A")
    eq = []
    for a1 in acts:
        for a2 in acts:
            u1, u2 = m[(a1, a2)]
            best1 = all(u1 >= m[(b, a2)][0] - tol for b in acts)
            best2 = all(u2 >= m[(a1, b)][1] - tol for b in acts)
            if best1 and best2:
                eq.append((a1, a2))
    return eq


def classify_rand(A: float, B: float, x: float, c: float) -> str:
    return classify_symmetric_2x2(rand_payoffs(A, B, x, c))


def rand_repeated_single_round_condition(A, B, x, c, p, C, F) -> bool:
    """RAND's historyless repeated-play condition for (Baseline, Baseline) to be a Nash equilibrium.

    p is the per-round probability that AGI is NOT developed, C and F are interim ROI payoffs
    (C: mutual baseline, F: accelerator against baseline). RAND's condition:
        ((0.5-x)(A-B) - c)(1-p) < (C-F) p
    """
    return ((0.5 - x) * (A - B) - c) * (1 - p) < (C - F) * p
