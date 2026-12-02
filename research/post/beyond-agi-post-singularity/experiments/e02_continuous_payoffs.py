"""E02-E04 - Continuous payoffs, diffusion and recursive compounding (mandatory table of section 11.2).

Independently recalculates the illustrative example: v0 = 100 utility/month, half-life 6 months,
gamma in {0, 0.03, 0.14}/month, r = 0.01/month, H = 36 months.
Evidence type: analytical results checked against independent quadrature.
"""
import math
import numpy as np
from scipy.integrate import quad
from _common import save
from post_singularity import advantage as av

CONFIG = {"v0": 100.0, "half_life": 6.0, "gammas": [0.0, 0.03, 0.14], "r": 0.01, "H": 36.0,
          "times": [0, 6, 12, 18, 24, 36]}


def run():
    lam = av.rate_from_half_life(CONFIG["half_life"])
    rows = []
    for g in CONFIG["gammas"]:
        v = av.advantage_flow(CONFIG["times"], CONFIG["v0"], lam, g)
        und = av.finite_horizon_value(CONFIG["v0"], lam, g, 0.0, CONFIG["H"])
        disc = av.finite_horizon_value(CONFIG["v0"], lam, g, CONFIG["r"], CONFIG["H"])
        inf = av.infinite_horizon_value(CONFIG["v0"], lam, g, CONFIG["r"])
        inf_undisc = av.infinite_horizon_value(CONFIG["v0"], lam, g, 0.0)
        q_und = quad(lambda t: CONFIG["v0"] * math.exp((g - lam) * t), 0, CONFIG["H"], epsabs=1e-12)[0]
        q_disc = quad(lambda t: CONFIG["v0"] * math.exp((g - lam - CONFIG["r"]) * t), 0, CONFIG["H"], epsabs=1e-12)[0]
        kind, T = av.doubling_or_half_life(lam, g)
        rows.append({"gamma": g, "lambda": lam, "net_rate": g - lam, "regime": av.regime(lam, g, CONFIG["r"]),
                     "v_at": dict(zip(map(str, CONFIG["times"]), v.tolist())),
                     "F_H_undiscounted": und, "F_H_discounted": disc,
                     "F_inf_discounted": inf, "F_inf_undiscounted": inf_undisc,
                     "quad_check_undiscounted_abs_err": abs(und - q_und), "quad_check_discounted_abs_err": abs(disc - q_disc),
                     "net_timescale_kind": kind, "net_timescale_months": T})
    # value surface for F06: F over (half-life, gamma)
    hls = np.linspace(1, 24, 93)
    gams = np.linspace(0, 0.2, 81)
    surf = []
    for hl in hls:
        lam_ = math.log(2) / hl
        surf.append([av.infinite_horizon_value(1.0, lam_, g, CONFIG["r"]) or float("nan") for g in gams])
    save("e02", "diffusion_table", {"rows": rows, "note_866": "100/(ln2/6) = %.3f is the UNDISCOUNTED infinite-horizon value; it is not the 36-month value." % (100 / lam)},
         CONFIG, "analytical_identity")
    save("e03", "value_surface", {"half_lives": hls, "gammas": gams, "F_per_unit_v0": surf, "r": CONFIG["r"]},
         CONFIG, "analytical_identity")
    # E04: trajectories for F05 (diffusion vs compounding)
    t = np.linspace(0, 36, 145)
    traj = {str(g): av.advantage_flow(t, CONFIG["v0"], lam, g) for g in CONFIG["gammas"] + [lam]}
    save("e04", "trajectories", {"t": t, "v": traj, "lambda": lam}, CONFIG, "analytical_identity")
    # modified RAND condition across lambda for F07 phase diagram: margin (0.5-x)F - c over (half-life, gamma)
    xs, c = 0.2, 300.0
    margin = [[av.modified_rand_margin(xs, av.infinite_horizon_value(100, math.log(2) / hl, g, CONFIG["r"]), c) for g in gams] for hl in hls]
    save("e04", "acceleration_phase", {"half_lives": hls, "gammas": gams, "margin": margin, "x": xs, "c": c, "v0": 100},
         {"x": xs, "c": c, "v0": 100, "r": CONFIG["r"]}, "analytical_identity")
    return rows


if __name__ == "__main__":
    for r in run():
        print({k: r[k] for k in ("gamma", "regime", "F_H_undiscounted", "F_H_discounted", "F_inf_discounted", "net_timescale_kind", "net_timescale_months")})
