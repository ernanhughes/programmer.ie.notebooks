"""E09 - Multi-level externalities: captured benefits vs diffuse harms.

Question: how does the internalised share of harm (theta) change privately optimal acceleration,
expected welfare and tail risk? Null: private and social optima coincide.
"""
import numpy as np
from _common import save
from post_singularity import externalities as ex

CONFIG = {"kappa": 2.0, "eta": 0.10, "Lambda": 8.0, "thetas": list(np.linspace(0, 1, 21)),
          "mc": {"n_draws": 20000, "seed": 9, "sigma": 0.3}}


def run():
    prm = ex.ExternalityParams(kappa=CONFIG["kappa"], eta=CONFIG["eta"], Lambda=CONFIG["Lambda"])
    actors = ex.DEFAULT_ACTORS
    a_soc = ex.social_optimum(actors, prm)
    W_soc = ex.social_welfare(a_soc, actors, prm)
    sweep = []
    for th in CONFIG["thetas"]:
        acts = ex.with_internalisation(actors, th)
        a_ne = ex.nash_equilibrium(acts, prm)
        dist = ex.welfare_distribution(a_ne, actors, prm, CONFIG["mc"]["n_draws"], CONFIG["mc"]["seed"], CONFIG["mc"]["sigma"])
        sweep.append({"theta": th, "a": a_ne, "total_acceleration": float(a_ne.sum()),
                      "welfare": ex.social_welfare(a_ne, actors, prm), **{"mc_" + k: v for k, v in dist.items()}})
    base_ne = ex.nash_equilibrium(actors, prm)
    by_actor = [{"actor": x.name, "b": x.b, "h": x.h, "theta": x.theta, "a_private": float(base_ne[i]), "a_social": float(a_soc[i]),
                 "private_payoff": ex.private_payoff(i, base_ne, actors, prm)} for i, x in enumerate(actors)]
    soc_dist = ex.welfare_distribution(a_soc, actors, prm, CONFIG["mc"]["n_draws"], CONFIG["mc"]["seed"], CONFIG["mc"]["sigma"])
    save("e09", "externalities", {"actors": by_actor, "social_optimum": a_soc, "welfare_social": W_soc,
                                  "welfare_baseline_ne": ex.social_welfare(base_ne, actors, prm),
                                  "p_cat_baseline": ex.catastrophe_prob(base_ne, prm.eta), "p_cat_social": ex.catastrophe_prob(a_soc, prm.eta),
                                  "social_mc": soc_dist, "sweep": sweep}, CONFIG, "illustrative")
    return by_actor, sweep, W_soc


if __name__ == "__main__":
    ba, sw, ws = run()
    for b in ba: print(b)
    print("W_soc", ws, "theta0", sw[0]["welfare"], "theta1", sw[-1]["welfare"])
