"""E06 - Imperfect verification: detection, false accusations and enforcement.

Question: how do detection probability d and false-alarm rate f change the discount factor
needed to sustain restraint, and how long does cooperation survive false alarms?
Closed form (derived and SymPy-verified): delta* = q / ((d - f) p + q (1 - f)).
A Monte Carlo of grim trigger vs a forgiving k-round punishment on noisy signals reports the
distribution of realised cooperation (stochastic; 2,000 runs per cell, fixed seed).
"""
import math
import numpy as np
from _common import save
from post_singularity import rand_model as rm
from post_singularity import repeated_games as rg

CONFIG = {"stage_from": {"x": 0.2, "v0_round": 120.0, "c_round": 75.0, "half_life": 6.0, "gamma": 0.03, "r": 0.01}, "detects": list(np.linspace(0.3, 1.0, 71)),
          "false_alarms": [0.0, 0.01, 0.05, 0.10], "mc": {"delta": 0.94, "rounds": 200, "runs": 2000, "seed": 11,
          "detect": 0.8, "false_alarm": 0.03, "punish_k": 4}}


def simulate_signals(strategy, detect, f, rounds, rng, k=4):
    """Both players intend to cooperate (so only false alarms occur; `detect` is unused on this path);
    returns the fraction of rounds with mutual cooperation."""
    state, punish = "coop", 0
    coop_rounds = 0
    for _ in range(rounds):
        if state == "coop":
            coop_rounds += 1
            if rng.random() < f:  # false alarm
                if strategy == "grim":
                    state = "war"
                else:
                    state, punish = "punish", k
        elif state == "punish":
            punish -= 1
            if punish <= 0:
                state = "coop"
    return coop_rounds / rounds


def run():
    sf = CONFIG["stage_from"]
    from post_singularity import advantage as av
    F = av.infinite_horizon_value(sf["v0_round"], math.log(2) / sf["half_life"], sf["gamma"], sf["r"])
    st = rg.hybrid_stage(sf["x"], F, sf["c_round"])
    grid = {str(f): [rg.noisy_grim_threshold(st, d, f) for d in CONFIG["detects"]] for f in CONFIG["false_alarms"]}
    mc = dict(CONFIG["mc"])
    q = st.T - st.R; p = st.R - st.P; dd = mc["delta"]
    # shortest punishment length that deters, from the exact value recursion (false alarms included)
    k_min = rg.forgiving_k_min(st, dd, mc["detect"], mc["false_alarm"])
    mc["punish_k"] = k_min
    rng = np.random.default_rng(mc["seed"])
    dist = {}
    for strat in ("grim", "forgiving"):
        vals = np.array([simulate_signals(strat, mc["detect"], mc["false_alarm"], mc["rounds"], rng, mc["punish_k"]) for _ in range(mc["runs"])])
        dist[strat] = {"mean": vals.mean(), "sd": vals.std(ddof=1), "q10": np.quantile(vals, 0.1), "q50": np.median(vals), "q90": np.quantile(vals, 0.9), "hist": np.histogram(vals, bins=20, range=(0, 1))[0]}
    # forgiving strategy incentive: deviation gain vs k-round punishment loss (detected with prob d)
    k = k_min
    VC, VD = rg.forgiving_values(st, dd, mc["detect"], mc["false_alarm"], k)
    VC1, VD1 = rg.forgiving_values(st, dd, mc["detect"], mc["false_alarm"], k - 1)
    forgiving_ok = VC >= VD
    loss = VC - VD
    save("e06", "verification", {"stage": st.as_dict(), "thresholds": grid, "detects": CONFIG["detects"], "perfect_threshold": rg.cooperation_threshold(st),
                                 "mc": dist, "forgiving_incentive": {"k_min": k_min, "VC_minus_VD_at_kmin": loss, "VC_minus_VD_at_kmin_minus_1": VC1 - VD1, "deters": forgiving_ok},
                                 "expected_coop_rounds_grim": rg.expected_cooperation_duration(mc["false_alarm"])}, CONFIG, "simulation_outcome")
    return grid, dist


if __name__ == "__main__":
    g, d = run(); print({k: (round(v["mean"], 3), round(v["sd"], 3)) for k, v in d.items()})
