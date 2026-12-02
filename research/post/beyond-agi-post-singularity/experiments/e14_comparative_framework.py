"""E14 - Comparative framework evaluation: B1 terminal race, B2 continuous competition,
B3 recursive ecosystem, B4 constrained recursive ecosystem (shared parameters; 200 seeds each).

Discriminating prediction: under B1 the relative frontier gap widens sharply after the threshold
and the acceleration incentive spikes as the threshold approaches; under B2 the gap is bounded
and mean-reverting; under B3 it can tip into persistent concentration when compounding beats
diffusion; under B4 saturation and bottlenecks bound it.
"""
import math
from dataclasses import asdict, replace
import numpy as np
from _common import save
from post_singularity import frameworks as fw

PRM = fw.FrameworkParams()
CONFIG = {"params": asdict(PRM), "n_runs": 200, "seed": 1000, "gamma_sweep": [0.0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06, 0.08]}


def run():
    out = {}
    for f in ("B1", "B2", "B3", "B4"):
        e = fw.ensemble(f, PRM, CONFIG["n_runs"], CONFIG["seed"])
        stride = 4
        out[f] = {"t": e["t"][::stride], **{k: v[::stride] for k, v in e.items() if k.endswith(("_mean", "_q10", "_q90"))},
                  "abs_rel_gap_final_mean": float(e["abs_rel_gap_final"].mean()),
                  "abs_rel_gap_final_q90": float(np.quantile(e["abs_rel_gap_final"], 0.9)),
                  "H_final_mean": float(e["H_final"].mean()),
                  "crossed_share": float(np.mean(np.isfinite(e["crossed_at"]))),
                  "crossed_median": float(np.nanmedian(e["crossed_at"])) if np.any(np.isfinite(e["crossed_at"])) else None,
                  "adapt_gap_max_mean": float(e["adapt_gap_mean"].max())}
    # B3 tipping: final |relative gap| vs gamma relative to diffusion d
    sweep = []
    for g in CONFIG["gamma_sweep"]:
        e = fw.ensemble("B3", replace(PRM, gamma=g), 100, CONFIG["seed"])
        sweep.append({"gamma": g, "gamma_over_d": g / PRM.d, "abs_rel_gap_final_mean": float(e["abs_rel_gap_final"].mean()),
                      "H_final_mean": float(e["H_final"].mean())})
    save("e14", "frameworks", {"frameworks": out, "b3_gamma_sweep": sweep}, CONFIG, "simulation_outcome")
    return out, sweep


if __name__ == "__main__":
    o, s = run()
    for k, v in o.items():
        print(k, {kk: v[kk] for kk in ("abs_rel_gap_final_mean", "abs_rel_gap_final_q90", "H_final_mean", "crossed_share", "crossed_median", "adapt_gap_max_mean")})
    for r in s: print(r)
