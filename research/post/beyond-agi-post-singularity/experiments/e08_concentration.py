"""E08 - Relative concentration versus aggregate growth.

 1. Counterexamples separating aggregate growth, absolute differences and relative concentration.
 2. Two-participant dynamics: equilibrium share p*(g1-g2, d), stability, convergence.
 3. Multi-participant capability network with recursive improvement, diffusion and exogenous
    innovation; decomposition of dH/dt by source using the exact identity.
 4. Sensitivity of the leadership ranking/HHI to capability normalisation and weights.
"""
import math
import numpy as np
from _common import save
from post_singularity import concentration as cc

CONFIG = {"two_player": {"g1": 0.06, "g2": 0.03, "d_grid": list(np.linspace(0.0, 0.1, 101)), "t_end": 240},
          "network": {"N": 5, "m": 6, "seed": 42, "t_end": 120, "diffusion": 0.02},
          "weights_draws": 2000}


def counterexamples():
    out = {}
    L0 = np.array([100.0, 200.0])
    L = np.array([L0 * 2 ** k for k in range(4)])
    out["equal_proportional"] = {"L": L, "H": cc.hhi(L), "abs_gap": L[:, 1] - L[:, 0], "Q": L.sum(1)}
    Ld = np.array([[1.0, 1.0, 1.0], [0.9, 0.6, 0.5]])
    out["concentration_despite_decline"] = {"L": Ld, "H": cc.hhi(Ld), "Q": Ld.sum(1)}
    t = np.linspace(0, 40, 41)
    Lg = np.stack([np.exp(0.05 * t), 2 * np.exp(0.05 * t)], 1)
    out["growth_without_concentration"] = {"t": t, "H": cc.hhi(Lg), "Q": Lg.sum(1)}
    # asymmetric diffusion
    W = np.array([[0, 0.1, 0.1], [0, 0, 0.0], [0, 0.0, 0]])
    sim = cc.simulate_capability_network(np.array([[1.0], [1.0], [1.0]]) * np.array([[1.0], [1.4], [1.6]]),
                                         [np.array([[0.02]])] * 3, W, np.zeros((3, 1)), 60, n=61)
    La = sim["X"][:, :, 0]
    out["asymmetric_diffusion"] = {"t": sim["t"], "H": cc.hhi(La), "share0": La[:, 0] / La.sum(1)}
    return out


def two_player():
    tp = CONFIG["two_player"]
    eq = [cc.two_player_equilibrium(tp["g1"], tp["g2"], d) for d in tp["d_grid"]]
    stab = [cc.two_player_stability(p, tp["g1"], tp["g2"], d) if p is not None else None for p, d in zip(eq, tp["d_grid"])]
    sims = {}
    for d in (0.0, 0.005, 0.02, 0.05):
        s = cc.simulate_two_player([1.0, 1.0], tp["g1"], tp["g2"], d, tp["t_end"], n=241)
        sims[str(d)] = {"t": s["t"], "p": s["p"], "H": s["H"], "Q": s["Q"], "gap": s["gap"], "p_star": cc.two_player_equilibrium(tp["g1"], tp["g2"], d)}
    return {"d_grid": tp["d_grid"], "p_star": eq, "stability_derivative": stab, "sims": sims}


def network():
    nw = CONFIG["network"]
    rng = np.random.default_rng(nw["seed"])
    N, m = nw["N"], nw["m"]
    X0 = rng.uniform(0.5, 1.5, (N, m)) * np.linspace(1.6, 0.8, N)[:, None]
    A_list = []
    for i in range(N):
        A = np.diag(rng.uniform(0.01, 0.04, m)) + 0.005 * rng.random((m, m))
        A_list.append(A)
    A_list[0] = A_list[0] + np.diag(np.full(m, 0.02))  # leader with stronger recursive improvement
    W = nw["diffusion"] * (np.ones((N, N)) - np.eye(N))
    U = np.full((N, m), 0.01)
    sim = cc.simulate_capability_network(X0, A_list, W, U, nw["t_end"], n=121)
    w = np.ones(m) / m
    L = cc.leadership(sim["X"], w)
    decomp = []
    for k in range(len(sim["t"])):
        X = sim["X"][k]
        rec = np.array([A_list[i] @ X[i] for i in range(N)]) @ w
        dif = np.array([(W[i][:, None] * (X - X[i])).sum(0) for i in range(N)]) @ w
        exo = U @ w
        parts = cc.hhi_decomposition(L[k], {"recursive": rec, "diffusion": dif, "exogenous": exo})
        total = cc.hhi_derivative(L[k], rec + dif + exo)
        decomp.append({**parts, "total": total})
    # numerical check of identity against finite differences of H
    H = cc.hhi(L)
    dH_fd = np.gradient(H, sim["t"])
    tot = np.array([d["total"] for d in decomp])
    identity_err = float(np.max(np.abs(dH_fd[2:-2] - tot[2:-2])))
    # weight / normalisation sensitivity
    draws = []
    rng2 = np.random.default_rng(1)
    Xf = sim["X"][-1]
    for _ in range(CONFIG["weights_draws"]):
        wr = rng2.dirichlet(np.ones(m))
        norm = rng2.choice(["none", "max", "mean"])
        scale = {"none": None, "max": Xf.max(0), "mean": Xf.mean(0)}[norm]
        Lr = cc.leadership(Xf, wr, scale)
        draws.append({"leader": int(np.argmax(Lr)), "H": float(cc.hhi(Lr))})
    leaders = np.bincount([d["leader"] for d in draws], minlength=N) / len(draws)
    Hs = np.array([d["H"] for d in draws])
    return {"t": sim["t"], "L": L, "H": H, "Q": L.sum(1), "decomposition": decomp, "identity_max_abs_err": identity_err,
            "weight_sensitivity": {"leader_frequency": leaders, "H_q05": np.quantile(Hs, 0.05), "H_q95": np.quantile(Hs, 0.95), "H_baseline": float(H[-1])}}


def run():
    ce = counterexamples(); tp = two_player(); nw = network()
    save("e08", "counterexamples", ce, CONFIG, "analytical_identity")
    save("e08", "two_player", tp, CONFIG, "mathematical_proposition")
    save("e08", "network", nw, CONFIG, "simulation_outcome")
    return tp, nw


if __name__ == "__main__":
    tp, nw = run()
    print("p* at d=0.02:", tp["p_star"][20], "identity err", nw["identity_max_abs_err"], nw["weight_sensitivity"])
