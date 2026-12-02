"""E12 - Societal adaptation gap under alternative technological trajectories.

Conceptual indices only (T and S are normalised, unmeasured). Compares slow, accelerated,
AI-assisted, resource-constrained AI-assisted and unequal-sector adaptation across linear,
exponential and capped-superexponential technology paths.
"""
import numpy as np
from _common import save
from post_singularity import adaptation as ad

CONFIG = {"months": 120, "dt": 0.1, "g": 0.03, "phi": 0.3, "cap": 50.0,
          "scenarios": {"slow": {"eta": 0.02}, "accelerated": {"eta": 0.08},
                        "ai_assisted": {"eta": 0.02, "beta_ai": 0.01},
                        "ai_assisted_resource_constrained": {"eta": 0.02, "beta_ai": 0.01, "ai_cap": 3.0}},
          "sectors": {"finance": 0.10, "software": 0.08, "education": 0.03, "health": 0.02, "justice": 0.01}}


def run():
    t = np.arange(0, CONFIG["months"] + CONFIG["dt"] / 2, CONFIG["dt"])
    out = {}
    for path in ("linear", "exponential", "superexponential_capped"):
        T = ad.T_trajectory(path, t, g=CONFIG["g"], phi=CONFIG["phi"], cap=CONFIG["cap"])
        res = {}
        for name, kw in CONFIG["scenarios"].items():
            r = ad.simulate_adaptation(t, T, ad.AdaptParams(**kw))
            res[name] = {"max_gap": r["max_gap"], "welfare": r["welfare"], "time_to_peak_gap": r["time_to_peak_gap"],
                         "G": r["G"][::10], "S": r["S"][::10]}
        sec = ad.sector_adaptation(t, T, CONFIG["sectors"], ad.AdaptParams())
        out[path] = {"t": t[::10], "T": T[::10], "scenarios": res,
                     "sectors": {k: {"max_gap": v["max_gap"], "G": v["G"][::10]} for k, v in sec.items()}}
    save("e12", "adaptation", out, CONFIG, "illustrative")
    return out


if __name__ == "__main__":
    o = run()
    for p, v in o.items():
        print(p, {k: (round(s["max_gap"], 2), round(s["welfare"], 1)) for k, s in v["scenarios"].items()})
