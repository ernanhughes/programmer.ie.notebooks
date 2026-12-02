"""E01 - RAND baseline: exact reproduction of the payoff matrix and full strategic classification.

Question: under RAND's own payoff structure, which strategic games arise over (x, A-B, c)?
Hypothesis: the PD region is exactly (0.5-x)(A-B) > c; the complement (x < 0.5) is a stag hunt,
which RAND calls a 'coordination game'.
Evidence type: analytical identity + exhaustive numerical classification (not empirical).
"""
import numpy as np
from _common import save
from post_singularity import rand_model as rm

CONFIG = {"A": 10.0, "B_grid": [0.0, 10.0], "x_grid": [0.0, 1.0], "c_grid": [0.0, 6.0], "n": 201}


def run():
    A = CONFIG["A"]
    xs = np.linspace(*CONFIG["x_grid"], CONFIG["n"])
    gaps = np.linspace(0.0, 10.0, CONFIG["n"])  # A - B
    cs = [0.5, 1.0, 2.0, 3.0]
    maps = {}
    counts = {}
    for c in cs:
        grid = []
        for gap in gaps:
            row = []
            for x in xs:
                row.append(rm.classify_rand(A, A - gap, x, c))
            grid.append(row)
        maps[str(c)] = grid
        flat = [g for row in grid for g in row]
        counts[str(c)] = {k: flat.count(k) for k in sorted(set(flat))}
    # consistency: PD iff margin > 0 (excluding ties)
    mismatches = 0
    checked = 0
    rng = np.random.default_rng(0)
    for _ in range(100000):
        B = rng.uniform(0, 10); x = rng.uniform(0, 1); c = rng.uniform(0.01, 6)
        m = rm.acceleration_margin(A, B, x, c)
        if abs(m) < 1e-9:
            continue
        checked += 1
        is_pd = rm.classify_rand(A, B, x, c) == "prisoners_dilemma"
        mismatches += int(is_pd != (m > 0))
    worked = {
        "example_pd": {"A": 10, "B": 4, "x": 0.2, "c": 1.0, "payoffs": rm.rand_payoffs(10, 4, 0.2, 1.0).as_dict(),
                       "class": rm.classify_rand(10, 4, 0.2, 1.0), "nash": rm.pure_nash_equilibria(10, 4, 0.2, 1.0)},
        "example_stag_hunt": {"A": 10, "B": 4, "x": 0.2, "c": 3.0, "payoffs": rm.rand_payoffs(10, 4, 0.2, 3.0).as_dict(),
                              "class": rm.classify_rand(10, 4, 0.2, 3.0), "nash": rm.pure_nash_equilibria(10, 4, 0.2, 3.0)},
        "example_harmony": {"A": 10, "B": 4, "x": 0.7, "c": 1.0, "class": rm.classify_rand(10, 4, 0.7, 1.0),
                            "nash": rm.pure_nash_equilibria(10, 4, 0.7, 1.0)},
    }
    save("e01", "classification", {"x": xs, "gap": gaps, "maps": maps, "counts": counts,
                                    "pd_iff_margin_checked": checked, "pd_iff_margin_mismatches": mismatches,
                                    "worked_examples": worked}, CONFIG, "analytical_identity")
    return mismatches


if __name__ == "__main__":
    print("mismatches:", run())
