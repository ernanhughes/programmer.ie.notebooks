"""E10 - Resource constraints, diminishing returns and physical bottlenecks.

Same superexponential core (K0=1, kappa=0.05, phi=0.3, t* = 66.7 months) under each constraint.
Reports whether the formal finite-time divergence survives and the late-time local growth exponent.
"""
import numpy as np
from _common import save
from post_singularity import growth as gr

CONFIG = {"K0": 1.0, "kappa": 0.05, "phi": 0.3, "t_end": 150.0, "dt": 0.01,
          "variants": {
              "unconstrained": {},
              "saturation": {"K_cap": 100.0},
              "research_difficulty": {"d_slope": 0.15},
              "depreciation": {"mu": 0.04},
              "compute_energy_cap": {"fb_max": 3.0},
              "experimental_delay": {"tau_e": 6.0},
              "energy_and_saturation": {"K_cap": 100.0, "mu": 0.01, "d_slope": 0.05},
          }}


def run():
    out = {}
    tstar = gr.divergence_time(CONFIG["K0"], CONFIG["kappa"], CONFIG["phi"])
    for name, kw in CONFIG["variants"].items():
        c = gr.Constraints(**kw)
        res = gr.integrate_constrained(CONFIG["K0"], CONFIG["kappa"], CONFIG["phi"], CONFIG["t_end"], c, dt=CONFIG["dt"], K_max=1e9)
        t, K = res["t"], res["K"]
        stride = 50
        ok = np.isfinite(K)
        out[name] = {"t": t[::stride], "K": K[::stride], "diverged": res["diverged"],
                     "t_divergence_detected": float(t[ok][-1]) if res["diverged"] else None,
                     "K_end": float(K[ok][-1])}
    # dt sensitivity for the saturated case
    sens = {}
    for name in ("saturation", "depreciation", "experimental_delay"):
        sens[name] = {}
        for dt in (0.05, 0.01, 0.002):
            r = gr.integrate_constrained(CONFIG["K0"], CONFIG["kappa"], CONFIG["phi"], CONFIG["t_end"], gr.Constraints(**CONFIG["variants"][name]), dt=dt, K_max=1e9)
            t_, K_ = r["t"], r["K"]
            ok = np.isfinite(K_)
            sens[name][str(dt)] = {"diverged": r["diverged"], "t_detect": float(t_[ok][-1]) if r["diverged"] else None, "K_end": float(K_[ok][-1])}
    save("e10", "constraints", {"t_star_unconstrained": tstar, "variants": out, "dt_sensitivity": sens}, CONFIG, "simulation_outcome")
    return out, tstar, sens


if __name__ == "__main__":
    out, ts, sens = run()
    print("t*", ts); print({k: (v["diverged"], v["t_divergence_detected"], round(v["K_end"], 2)) for k, v in out.items()}); print(sens)
