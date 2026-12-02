"""E05 - Repeated strategic games: one-shot, finite, indefinite; grim, TFT, forgiving strategies.

Questions
 1. In the diffusion-adjusted RAND game, how does the grim-trigger threshold delta* vary with
    diffusion (lambda) and exclusive compounding (gamma)?  (analytical + numerical)
 2. Is the reduced-form stage accounting free of double counting? (numerical demonstration)
 3. How much does state-dependent (nonlinear) compounding change the effective F? (simulation)
 4. How do strategies fare under implementation noise? (stochastic simulation, distributions)
Null hypothesis for (1): delta* does not depend on lambda or gamma.
"""
import math
import numpy as np
from _common import save
from post_singularity import advantage as av
from post_singularity import rand_model as rm
from post_singularity import repeated_games as rg

CONFIG = {"x": 0.2, "a": 40.0, "tau": 3.0, "c_rate": 25.0, "r": 0.01, "rho": 0.97,
          "half_lives": list(np.linspace(1, 24, 93)), "gammas": list(np.linspace(0, 0.2, 81)),
          "tournament": {"delta": 0.95, "errors": [0.0, 0.01, 0.05, 0.10], "n_matches": 300, "seed": 20261202}}


def run():
    x, a, tau, c_rate, r = CONFIG["x"], CONFIG["a"], CONFIG["tau"], CONFIG["c_rate"], CONFIG["r"]
    v0, c = a * tau, c_rate * tau
    delta = rg.discount_factor(r, tau, CONFIG["rho"])
    hls = np.array(CONFIG["half_lives"]); gams = np.array(CONFIG["gammas"])
    dstar = np.full((len(hls), len(gams)), np.nan)
    for i, hl in enumerate(hls):
        lam = math.log(2) / hl
        for j, g in enumerate(gams):
            F = av.infinite_horizon_value(v0, lam, g, r)
            dstar[i, j] = rg.hybrid_threshold(x, F, c)
    # 1-D slices for F08/F09
    lam_grid = np.linspace(0.02, 0.6, 200)
    slice_lam = {str(g): [rg.hybrid_threshold(x, av.infinite_horizon_value(v0, l, g, r), c) for l in lam_grid] for g in (0.0, 0.03, 0.06)}
    # numeric verification of threshold by brute-force value comparison
    brute_err = []
    for hl in (3, 6, 12):
        lam = math.log(2) / hl
        F = av.infinite_horizon_value(v0, lam, 0.0, r)
        st = rg.hybrid_stage(x, F, c)
        ds = rg.cooperation_threshold(st)
        if 0 < ds < 1:
            grid = np.linspace(0.0, 0.999, 99901)
            ok = [d for d in grid if rg.grim_trigger_values(st, d)[0] >= rg.grim_trigger_values(st, d)[1]]
            brute_err.append(abs(min(ok) - ds))
    # double counting check
    rng = np.random.default_rng(7)
    acc = []
    for g in (0.0, 0.05, 0.1):
        acts = [tuple(rng.choice(["C", "D"], 2)) for _ in range(80)]
        acc.append({"gamma": g, **rg.simulate_linear_lead_accounting(acts, x, a, c_rate, math.log(2) / 6, g, r, tau)})
    # state dependence: compounding only while ahead, with and without saturation
    lam6 = math.log(2) / 6
    sd = []
    for gl, gg, cap in [(0.05, 0.05, None), (0.10, 0.0, None), (0.10, 0.0, 1000.0), (0.10, 0.0, 300.0), (0.12, 0.0, None), (0.12, 0.0, 300.0)]:
        res = rg.state_dependent_deviation_gain(x, a, c_rate, lam6, gl, gg, r, tau, cap=cap)
        lin = 1.0 / (lam6 + r - gl) if lam6 + r > gl else math.inf
        sd.append({"gamma_lead": gl, "gamma_lag": gg, "cap": cap, "F_multiplier": res["F_multiplier"], "linear_multiplier": lin})
    # tournament under noise
    st = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    tour = {}
    for e in CONFIG["tournament"]["errors"]:
        tour[str(e)] = rg.tournament(st, CONFIG["tournament"]["delta"], e, CONFIG["tournament"]["n_matches"], CONFIG["tournament"]["seed"])
    # finite vs indefinite
    finite = {"pd_10_rounds_spe": rg.finite_horizon_spe_actions(st, 10), "indefinite_threshold": rg.cooperation_threshold(st)}
    save("e05", "thresholds", {"half_lives": hls, "gammas": gams, "delta_star": dstar, "delta_available": delta,
                               "lambda_grid": lam_grid, "slices": slice_lam, "brute_force_abs_err": brute_err,
                               "v0_round": v0, "c_round": c}, CONFIG, "mathematical_proposition")
    save("e05", "accounting_check", {"cases": acc}, CONFIG, "numerical_demonstration")
    save("e05", "state_dependence", {"cases": sd}, CONFIG, "simulation_outcome")
    save("e05", "tournament", {"stage": st.as_dict(), "results": tour, "finite": finite}, CONFIG, "simulation_outcome")
    return dstar, brute_err, acc, sd


if __name__ == "__main__":
    d, be, acc, sd = run()
    print("brute force err", be); print("accounting", [round(x["rel_error"], 18) for x in acc]); print(sd)
