"""E07 - Nonlinear innovation networks (our own specification; NOT a reproduction of Davidson et al.).

Questions
 1. Single stock: do numerical solutions match the closed form, and is t* correct? (validation)
 2. Symmetric network: does divergence occur iff sum_j beta_j > 1? (proposition, validated)
 3. Heterogeneous networks: does finite-time divergence track rho(beta) > 1? (numerical exploration,
    random matrices; reported as a demonstration for this specification only)
"""
import math
import numpy as np
from _common import save
from post_singularity import growth as gr

CONFIG = {"single": {"K0": 1.0, "kappa": 0.05, "phis": [-0.3, 0.0, 0.3]}, "t_end": 60,
          "random_networks": {"n": 400, "m": 6, "seed": 3, "t_end": 400, "K_max": 1e20, "b": 0.05},
          "default_scales": [0.6, 1.0, 1.4, 1.6, 1.8]}


def run():
    s = CONFIG["single"]
    t = np.linspace(0, CONFIG["t_end"], 241)
    single = {}
    for phi in s["phis"]:
        cf = gr.closed_form_K(t, s["K0"], s["kappa"], phi)
        single[str(phi)] = {"t": t, "K": cf, "t_star": gr.divergence_time(s["K0"], s["kappa"], phi), "regime": gr.growth_regime(phi)}
    # symmetric reduction
    sym = []
    for total in [0.8, 0.95, 1.05, 1.2, 1.5]:
        beta = np.full((3, 3), total / 3)
        out = gr.integrate_network(np.ones(3), np.full(3, 0.1), np.ones(3), beta, np.zeros(3), t_end=200, K_max=1e15)
        pred = gr.divergence_time(1.0, 0.1, total - 1)
        sym.append({"sum_beta": total, "diverged": out["diverged"], "t_stop": out["t_stop"], "t_star_pred": pred})
    # random heterogeneous networks
    rn = CONFIG["random_networks"]
    rng = np.random.default_rng(rn["seed"])
    rows = []
    for _ in range(rn["n"]):
        density = rng.uniform(0.3, 1.0)
        beta = rng.uniform(0, 0.6, (rn["m"], rn["m"])) * (rng.random((rn["m"], rn["m"])) < density)
        np.fill_diagonal(beta, rng.uniform(0.1, 0.6, rn["m"]))
        rho = gr.spectral_radius(beta)
        out = gr.integrate_network(np.ones(rn["m"]), np.full(rn["m"], rn["b"]), np.ones(rn["m"]), beta, np.zeros(rn["m"]),
                                   t_end=rn["t_end"], K_max=rn["K_max"], n=50)
        rows.append({"rho": rho, "diverged": out["diverged"], "t_stop": out["t_stop"]})
    # horizon / threshold sensitivity: re-test every network with a longer horizon and higher threshold.
    # "crossing" = K exceeds K_max before t_end; "blow-up" = crossing under BOTH settings, with the
    # longer run stopping well before its horizon (finite-time behaviour rather than slow growth).
    long_rows = []
    rng = np.random.default_rng(rn["seed"])
    for k in range(rn["n"]):
        density = rng.uniform(0.3, 1.0)
        beta = rng.uniform(0, 0.6, (rn["m"], rn["m"])) * (rng.random((rn["m"], rn["m"])) < density)
        np.fill_diagonal(beta, rng.uniform(0.1, 0.6, rn["m"]))
        out = gr.integrate_network(np.ones(rn["m"]), np.full(rn["m"], rn["b"]), np.ones(rn["m"]), beta, np.zeros(rn["m"]),
                                   t_end=1600, K_max=1e100, n=50)
        rows[k]["crossed_long"] = out["diverged"]
        rows[k]["t_stop_long"] = out["t_stop"]
        rows[k]["blowup"] = bool(rows[k]["diverged"] and out["diverged"] and out["t_stop"] < 0.9 * 1600)
    rho = np.array([r["rho"] for r in rows]); div = np.array([r["diverged"] for r in rows])
    blow = np.array([r["blowup"] for r in rows])
    agree_blowup = float(np.mean((rho > 1) == blow))
    agree_blowup_far = float(np.mean(((rho > 1) == blow)[np.abs(rho - 1) > 0.1]))
    mismatches = [{"rho": float(r["rho"]), "crossed_short": r["diverged"], "blowup": r["blowup"]} for r in rows if (r["rho"] > 1) != r["blowup"]]
    agree = float(np.mean((rho > 1) == div))
    far = (np.abs(rho - 1) > 0.1)
    agree_far = float(np.mean(((rho > 1) == div)[far]))
    # default 6-sector network at several scales (with depreciation off)
    dflt = []
    for sc in CONFIG["default_scales"]:
        net = gr.default_network(sc)
        out = gr.integrate_network(net["K0"], net["b"], net["R"], net["beta"], net["mu"], t_end=400, K_max=1e20)
        dflt.append({"scale": sc, "rho": gr.spectral_radius(net["beta"]), "diverged": out["diverged"], "t_stop": out["t_stop"],
                     "t": out["t"], "K": out["K"]})
    save("e07", "networks", {"single": single, "symmetric": sym, "random": rows, "agreement_rho_gt_1": agree,
                             "agreement_away_from_boundary": agree_far, "n_far": int(far.sum()), "default": dflt,
                             "agreement_blowup_robust": agree_blowup, "agreement_blowup_away_from_boundary": agree_blowup_far,
                             "mismatches_blowup": mismatches,
                             "note": "'diverged' = K crossed 1e20 before t=400 (threshold crossing). 'blowup' requires crossing 1e100 before 0.9*1600 as well."},
         CONFIG, "numerical_demonstration")
    return sym, agree, agree_far


if __name__ == "__main__":
    sym, a, af = run(); print(sym); print("agreement", a, "away from boundary", af)
