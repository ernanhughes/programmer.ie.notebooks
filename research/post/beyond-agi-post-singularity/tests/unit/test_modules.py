"""Tests for modules not covered elsewhere, plus code-vs-symbolic checks of closed forms."""
import math

import numpy as np
import pandas as pd
import pytest
import sympy as sp

from post_singularity import adaptation as ad
from post_singularity import advantage as av
from post_singularity import concentration as cc
from post_singularity import empirical as em
from post_singularity import externalities as ex
from post_singularity import frameworks as fw
from post_singularity import governance as gv
from post_singularity import rand_model as rm
from post_singularity import repeated_games as rg


# ---------------------------------------------------------------- code vs symbolic oracles
def test_code_hybrid_threshold_matches_symbolic():
    x, F, c = sp.symbols("x F c", positive=True)
    expr = 1 - c / ((sp.Rational(1, 2) - x) * F)
    f = sp.lambdify((x, F, c), expr)
    for xv, Fv, cv in [(0.2, 1000, 75), (0.1, 500, 30), (0.3, 2000, 100)]:
        assert rg.hybrid_threshold(xv, Fv, cv) == pytest.approx(f(xv, Fv, cv), rel=1e-12)


def test_code_noisy_threshold_matches_independent_root():
    st = rm.StagePayoffs(R=0.0, S=-450.0, T=300.0, P=-75.0)
    d, f = 0.8, 0.05
    code = rg.noisy_grim_threshold(st, d, f)
    delta = sp.symbols("delta", positive=True)
    VP = st.P / (1 - delta)
    VC = (st.R + delta * f * VP) / (1 - delta * (1 - f))
    VD = st.T + delta * ((1 - d) * VC + d * VP)
    root = sp.nsolve(VC - VD, delta, 0.9)
    assert code == pytest.approx(float(root), rel=1e-9)


def test_code_finite_horizon_matches_symbolic_integral():
    t = sp.symbols("t")
    for gam in (0.0, 0.05, 0.2):
        exact = float(sp.integrate(100 * sp.exp((gam - 0.1 - 0.01) * t), (t, 0, 36)))
        assert av.finite_horizon_value(100, 0.1, gam, 0.01, 36) == pytest.approx(exact, rel=1e-12)


def test_code_two_player_equilibrium_is_root():
    for g1, g2, d in [(0.06, 0.03, 0.02), (0.1, 0.0, 0.01), (0.03, 0.06, 0.02)]:
        ps = cc.two_player_equilibrium(g1, g2, d)
        assert cc.two_player_pdot(ps, g1, g2, d) == pytest.approx(0, abs=1e-12)


# ---------------------------------------------------------------- repeated games extras
def test_finite_horizon_chicken_raises():
    with pytest.raises(ValueError):
        rg.finite_horizon_spe_actions(rm.StagePayoffs(R=3, S=1, T=5, P=0), 3)


def test_finite_horizon_stag_hunt_returns_payoff_dominant():
    assert rg.finite_horizon_spe_actions(rm.StagePayoffs(R=5, S=0, T=3, P=1), 3) == ["C"] * 3


def test_forgiving_kmin_is_minimal_and_reduces_to_grim():
    st = rg.hybrid_stage(0.2, av.infinite_horizon_value(120, math.log(2) / 6, 0.03, 0.01), 75)
    k = rg.forgiving_k_min(st, 0.94, 0.8, 0.03)
    VC, VD = rg.forgiving_values(st, 0.94, 0.8, 0.03, k)
    VC1, VD1 = rg.forgiving_values(st, 0.94, 0.8, 0.03, k - 1)
    assert VC >= VD and VC1 < VD1
    # very long punishment approximates grim trigger
    VCg, VDg = rg.noisy_grim_values(st, 0.94, 0.8, 0.03)
    VCl, VDl = rg.forgiving_values(st, 0.94, 0.8, 0.03, 5000)
    assert VCl == pytest.approx(VCg, rel=1e-6) and VDl == pytest.approx(VDg, rel=1e-6)


# ---------------------------------------------------------------- externalities
def test_nash_satisfies_first_order_conditions():
    prm = ex.ExternalityParams(kappa=2.0, eta=0.1, Lambda=8.0)
    a = ex.nash_equilibrium(ex.DEFAULT_ACTORS, prm)
    for k, x in enumerate(ex.DEFAULT_ACTORS):
        eps = 1e-6
        up = a.copy(); up[k] = min(1, a[k] + eps)
        dn = a.copy(); dn[k] = max(0, a[k] - eps)
        assert ex.private_payoff(k, a, ex.DEFAULT_ACTORS, prm) >= max(ex.private_payoff(k, up, ex.DEFAULT_ACTORS, prm),
                                                                      ex.private_payoff(k, dn, ex.DEFAULT_ACTORS, prm)) - 1e-9


def test_social_optimum_beats_nash_and_full_internalisation_helps():
    prm = ex.ExternalityParams(kappa=2.0, eta=0.1, Lambda=8.0)
    a_ne = ex.nash_equilibrium(ex.DEFAULT_ACTORS, prm)
    a_so = ex.social_optimum(ex.DEFAULT_ACTORS, prm)
    assert ex.social_welfare(a_so, ex.DEFAULT_ACTORS, prm) >= ex.social_welfare(a_ne, ex.DEFAULT_ACTORS, prm)
    a1 = ex.nash_equilibrium(ex.with_internalisation(ex.DEFAULT_ACTORS, 1.0), prm)
    assert a1.sum() < a_ne.sum()


def test_cvar_below_mean():
    prm = ex.ExternalityParams(kappa=2.0, eta=0.1, Lambda=8.0)
    a = ex.nash_equilibrium(ex.DEFAULT_ACTORS, prm)
    d = ex.welfare_distribution(a, ex.DEFAULT_ACTORS, prm, 5000, 1)
    assert d["cvar_5"] <= d["q05"] <= d["mean"]


# ---------------------------------------------------------------- governance
def test_governance_levers_move_threshold_in_expected_direction():
    base = gv.GovParams()
    b = gv.evaluate(base)
    from dataclasses import replace
    assert gv.evaluate(replace(base, lam=base.lam * 2))["delta_star_perfect"] < b["delta_star_perfect"]
    assert gv.evaluate(replace(base, gamma=0.0))["delta_star_perfect"] < b["delta_star_perfect"]
    assert gv.evaluate(replace(base, detect=0.99, false_alarm=0.0))["delta_star_noisy"] <= b["delta_star_noisy"]
    assert gv.evaluate(replace(base, tau=1.0))["delta"] > b["delta"]


def test_governance_perfect_threshold_matches_hybrid():
    base = gv.GovParams()
    r = gv.evaluate(base)
    F = av.infinite_horizon_value(base.a * base.tau, base.lam, base.gamma, base.r)
    assert r["delta_star_perfect"] == pytest.approx(rg.hybrid_threshold(base.x, F, base.c_rate * base.tau))


# ---------------------------------------------------------------- adaptation
def test_adaptation_gap_zero_when_institutions_instant():
    t = np.linspace(0, 50, 501)
    T = ad.T_trajectory("linear", t)
    out = ad.simulate_adaptation(t, T, ad.AdaptParams(eta=100.0))
    assert out["max_gap"] < 0.02


def test_faster_institutions_smaller_gap():
    t = np.linspace(0, 100, 1001)
    T = ad.T_trajectory("exponential", t)
    slow = ad.simulate_adaptation(t, T, ad.AdaptParams(eta=0.02))["max_gap"]
    fast = ad.simulate_adaptation(t, T, ad.AdaptParams(eta=0.08))["max_gap"]
    assert fast < slow


# ---------------------------------------------------------------- frameworks
def test_b2_gap_mean_reverts():
    prm = fw.FrameworkParams(L0=(2.0, 1.0))
    e = fw.ensemble("B2", prm, 30, 7)
    assert e["abs_rel_gap_final"].mean() < 0.1


def test_b4_incentive_no_endpoint_jump():
    prm = fw.FrameworkParams()
    s = fw.simulate("B4", prm, 3)
    assert abs(s["q"][-1] - s["q"][-2]) < 1.0


def test_b1_threshold_crossing_locks_gap():
    e = fw.ensemble("B1", fw.FrameworkParams(), 20, 5)
    assert np.all(np.isfinite(e["crossed_at"]))
    assert e["abs_rel_gap_final"].mean() > 0.3


# ---------------------------------------------------------------- empirical
def _toy():
    rows = [("c1", "2024-01-01", "API access", 100), ("o1", "2024-03-01", "Open weights (unrestricted)", 100),
            ("c2", "2024-06-01", "API access", 110), ("o2", "2024-10-01", "Open weights (unrestricted)", 110)]
    return pd.DataFrame(rows, columns=["model_name", "release_date", "accessibility", "eci_score"])


def test_lag_on_toy_frontiers(tmp_path):
    p = tmp_path / "toy.csv"
    _toy().to_csv(p, index=False)
    df = em.load_eci(str(p))
    lag = em.horizontal_lag(df)
    assert lag["lag_months"].tolist() == pytest.approx([60 / em.DAYS_PER_MONTH, 122 / em.DAYS_PER_MONTH])


def test_lag_zero_for_identical_frontiers(tmp_path):
    rows = [("c", "2024-01-01", "API access", 100), ("o", "2024-01-01", "Open weights (unrestricted)", 100)]
    p = tmp_path / "t.csv"
    pd.DataFrame(rows, columns=["model_name", "release_date", "accessibility", "eci_score"]).to_csv(p, index=False)
    assert em.horizontal_lag(em.load_eci(str(p)))["lag_months"].iloc[0] == 0


def test_rand_full_classification_including_a_less_than_b():
    rng = np.random.default_rng(11)
    for _ in range(20000):
        A, B = rng.uniform(0.1, 10, 2)
        x = rng.uniform(0, 1)
        c = rng.uniform(0.01, 5)
        m = rm.acceleration_margin(A, B, x, c)
        k = (0.5 - x) * (A - B)
        if min(abs(m), abs(k), abs(m + c)) < 1e-6:
            continue
        cls = rm.classify_rand(A, B, x, c)
        if m > 0:
            assert cls == "prisoners_dilemma"
        elif k > 0:
            assert cls == "stag_hunt"        # (0.5-x)(A-B) in (0, c)
        else:
            assert cls == "harmony"          # (0.5-x)(A-B) < 0: restraint dominant
