import math

import numpy as np
import pytest
from scipy.integrate import quad

from post_singularity import advantage as av
from post_singularity import concentration as cc
from post_singularity import growth as gr
from post_singularity import rand_model as rm
from post_singularity import repeated_games as rg

LAM6 = math.log(2) / 6


# ----------------------------------------------------------------------------- RAND

@pytest.mark.parametrize("A,B,x,c,expected", [
    (10, 4, 0.2, 1.0, "prisoners_dilemma"),   # (0.3)(6) = 1.8 > 1
    (10, 4, 0.2, 3.0, "stag_hunt"),           # 1.8 < 3 -> RAND 'coordination game'
    (10, 4, 0.7, 1.0, "harmony"),             # x > 0.5: RAND 'Pareto-optimal game'
])
def test_rand_classification(A, B, x, c, expected):
    assert rm.classify_rand(A, B, x, c) == expected


def test_rand_pd_condition_matches_full_ordering_on_grid():
    rng = np.random.default_rng(0)
    for _ in range(5000):
        B = rng.uniform(0.1, 10)
        A = B + rng.uniform(0.01, 10)
        x = rng.uniform(0.0, 0.49)
        c = rng.uniform(0.01, 5)
        margin = rm.acceleration_margin(A, B, x, c)
        if abs(margin) < 1e-6:
            continue
        cls = rm.classify_rand(A, B, x, c)
        assert cls == ("prisoners_dilemma" if margin > 0 else "stag_hunt")


def test_rand_equilibria():
    assert rm.pure_nash_equilibria(10, 4, 0.2, 1.0) == [("A", "A")]
    assert set(rm.pure_nash_equilibria(10, 4, 0.2, 3.0)) == {("B", "B"), ("A", "A")}
    assert rm.pure_nash_equilibria(10, 4, 0.7, 1.0) == [("B", "B")]


def test_rand_structure_unilateral_condition_implies_full_pd_ordering():
    # Within RAND's structure P - S = (T - R) + c and R - P = c, so with c > 0, T > R implies T > R > P > S.
    rng = np.random.default_rng(5)
    for _ in range(5000):
        A, B = rng.uniform(0.1, 10, 2)
        x = rng.uniform(0, 1)
        c = rng.uniform(0.01, 5)
        p = rm.rand_payoffs(A, B, x, c)
        if p.T - p.R > 1e-9:
            assert rm.classify_symmetric_2x2(p) == "prisoners_dilemma"


def test_unilateral_condition_alone_is_not_classification_in_extensions():
    # Superadditive risk: c1 when one side accelerates, c2 > c1 when both do. T > R still holds,
    # but P < S, so the game is chicken, not a prisoner's dilemma.
    A, B, x, c1, c2 = 10.0, 4.0, 0.2, 0.5, 4.0
    p = rm.StagePayoffs(R=0.5 * (A + B), S=x * A + (1 - x) * B - c1, T=(1 - x) * A + x * B - c1, P=0.5 * (A + B) - c2)
    assert p.T > p.R
    assert rm.classify_symmetric_2x2(p) == "chicken"


# ----------------------------------------------------------------------------- advantage

@pytest.mark.parametrize("gamma", [0.0, 0.03, LAM6, LAM6 + 0.01, 0.14])
@pytest.mark.parametrize("r", [0.0, 0.01])
def test_finite_horizon_matches_quadrature(gamma, r):
    H = 36
    analytic = av.finite_horizon_value(100, LAM6, gamma, r, H)
    numeric, err = quad(lambda t: 100 * math.exp((gamma - LAM6 - r) * t), 0, H, epsabs=1e-12, epsrel=1e-12)
    assert analytic == pytest.approx(numeric, rel=1e-10)


def test_finite_horizon_stable_near_zero_k():
    lam, r = 0.05, 0.01
    for eps in [1e-6, 1e-9, 1e-12, 0.0, -1e-12, -1e-9]:
        gamma = lam + r + eps
        v = av.finite_horizon_value(100, lam, gamma, r, 36)
        assert v == pytest.approx(100 * 36, rel=1e-4)


def test_finite_horizon_converges_to_infinite():
    for gamma in [0.0, 0.03, 0.1]:
        Finf = av.infinite_horizon_value(100, LAM6, gamma, 0.01)
        assert av.finite_horizon_value(100, LAM6, gamma, 0.01, 1e5) == pytest.approx(Finf, rel=1e-9)


def test_divergence_detection():
    assert av.infinite_horizon_value(100, LAM6, LAM6 + 0.01, 0.01) is None
    assert av.infinite_horizon_value(100, LAM6, LAM6 + 0.02, 0.01) is None
    assert av.regime(LAM6, LAM6 + 0.01, 0.01) == "divergent"


def test_regimes():
    assert av.regime(LAM6, 0.0, 0.01) == "diffusion_dominant"
    assert av.regime(LAM6, LAM6, 0.01) == "persistent"
    assert av.regime(LAM6, LAM6 + 0.005, 0.01) == "compounding_dominant"


def test_half_life_and_doubling():
    kind, T = av.doubling_or_half_life(LAM6, 0.0)
    assert kind == "half_life" and T == pytest.approx(6.0)
    kind, T = av.doubling_or_half_life(LAM6, LAM6 + math.log(2) / 10)
    assert kind == "doubling_time" and T == pytest.approx(10.0)
    assert av.doubling_or_half_life(LAM6, LAM6)[0] == "constant"


def test_lag_is_not_half_life():
    # constant 4-month lag rectangle vs exponential with 4-month half-life: different PVs
    rect = av.lag_rectangle_value(100, 4, 0.01)
    expo = av.infinite_horizon_value(100, math.log(2) / 4, 0.0, 0.01)
    assert abs(rect - expo) / rect > 0.2
    lam_eq = av.equivalent_diffusion_rate_for_lag(4, 0.01)
    assert av.infinite_horizon_value(100, lam_eq, 0, 0.01) == pytest.approx(rect, rel=1e-12)


# ----------------------------------------------------------------------------- repeated games

def test_grim_threshold_numeric():
    p = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    d = rg.cooperation_threshold(p)
    assert d == pytest.approx(0.5)
    UC, UD = rg.grim_trigger_values(p, d + 1e-6)
    assert UC >= UD
    UC, UD = rg.grim_trigger_values(p, d - 1e-3)
    assert UC < UD


def test_hybrid_threshold_monotone_in_diffusion_and_compounding():
    x, c, v0, r = 0.2, 30.0, 100.0, 0.01
    lams = np.linspace(0.05, 0.5, 20)
    ds = [rg.hybrid_threshold(x, av.infinite_horizon_value(v0, l, 0.0, r), c) for l in lams]
    assert all(a >= b for a, b in zip(ds, ds[1:]))
    gams = np.linspace(0.0, 0.1, 20)
    ds = [rg.hybrid_threshold(x, av.infinite_horizon_value(v0, 0.115, g, r), c) for g in gams]
    assert all(a <= b for a, b in zip(ds, ds[1:]))


def test_hybrid_threshold_divergent_limit_is_one():
    assert rg.hybrid_threshold(0.2, None, 10) == 1.0


def test_hybrid_threshold_zero_when_restraint_already_dominant():
    assert rg.hybrid_threshold(0.2, 10.0, 100.0) == 0.0


def test_no_double_counting_under_linear_dynamics():
    rng = np.random.default_rng(1)
    acts = [tuple(rng.choice(["C", "D"], 2)) for _ in range(60)]
    res = rg.simulate_linear_lead_accounting(acts, x=0.2, a=40, c_rate=25, lam=LAM6, gamma=0.05, r=0.01, tau=3)
    assert res["rel_error"] < 1e-9


def test_noisy_threshold_reduces_to_perfect():
    p = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    assert rg.noisy_grim_threshold(p, 1.0, 0.0) == pytest.approx(rg.cooperation_threshold(p))


def test_noisy_threshold_matches_value_comparison():
    p = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    ds = rg.noisy_grim_threshold(p, 0.8, 0.05)
    VC, VD = rg.noisy_grim_values(p, ds + 1e-7, 0.8, 0.05)
    assert VC >= VD - 1e-9
    VC, VD = rg.noisy_grim_values(p, ds - 1e-3, 0.8, 0.05)
    assert VC < VD


def test_finite_repetition_unravels_pd():
    p = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    assert rg.finite_horizon_spe_actions(p, 10) == ["D"] * 10


# ----------------------------------------------------------------------------- growth

@pytest.mark.parametrize("phi", [-0.3, -0.05, 0.05, 0.3])
def test_nonlinear_closed_form_vs_ode(phi):
    K0, kappa = 1.0, 0.1
    t_end = 0.9 * gr.divergence_time(K0, kappa, phi) if phi > 0 else 50
    sol = gr.integrate_single(K0, kappa, phi, t_end)
    cf = gr.closed_form_K(sol["t"], K0, kappa, phi)
    assert np.allclose(sol["K"], cf, rtol=1e-6)


def test_exponential_case():
    sol = gr.integrate_single(1.0, 0.1, 0.0, 20)
    assert np.allclose(sol["K"], np.exp(0.1 * sol["t"]), rtol=1e-7)


def test_divergence_reported_not_clipped():
    t_star = gr.divergence_time(1.0, 0.1, 0.5)
    sol = gr.integrate_single(1.0, 0.1, 0.5, 2 * t_star, K_max=1e8)
    assert sol["diverged"] and sol["t_stop"] < 1.01 * t_star


def test_saturation_bounds_growth():
    c = gr.Constraints(K_cap=50.0)
    out = gr.integrate_constrained(1.0, 0.1, 0.3, 200, c)
    assert not out["diverged"]
    assert np.nanmax(out["K"]) <= 50.0 + 1e-6


def test_symmetric_network_reduces_to_single_stock():
    beta = np.full((3, 3), 0.4)  # row sums 1.2 -> phi = 0.2
    K0 = np.ones(3)
    out = gr.integrate_network(K0, np.full(3, 0.1), np.ones(3), beta, np.zeros(3), t_end=80, K_max=1e10)
    t_star = gr.divergence_time(1.0, 0.1, 0.2)
    assert out["diverged"] and out["t_stop"] == pytest.approx(t_star, rel=0.05)


# ----------------------------------------------------------------------------- concentration

def test_hhi_bounds():
    rng = np.random.default_rng(2)
    for n in [2, 5, 20]:
        L = rng.uniform(0.01, 10, size=(100, n))
        H = cc.hhi(L)
        assert np.all(H >= 1 / n - 1e-12) and np.all(H <= 1 + 1e-12)


def test_hhi_derivative_matches_finite_difference():
    rng = np.random.default_rng(3)
    L = rng.uniform(1, 5, 6)
    Ld = rng.normal(size=6)
    h = 1e-6
    fd = (cc.hhi(L + h * Ld) - cc.hhi(L - h * Ld)) / (2 * h)
    assert cc.hhi_derivative(L, Ld) == pytest.approx(fd, rel=1e-6)


def test_two_player_equilibrium_stable_and_simulated():
    g1, g2, d = 0.06, 0.03, 0.02
    ps = cc.two_player_equilibrium(g1, g2, d)
    assert 0.5 < ps < 1
    assert cc.two_player_stability(ps, g1, g2, d) < 0
    sim = cc.simulate_two_player([1.0, 1.0], g1, g2, d, t_end=600)
    assert sim["p"][-1] == pytest.approx(ps, abs=1e-4)


def test_spectral_abscissa_vs_radius():
    A = np.array([[-0.5, 0.0], [0.0, -0.2]])
    assert cc.spectral_abscissa(A) == pytest.approx(-0.2)
    assert gr.spectral_radius(A) == pytest.approx(0.5)


def test_laplacian_properties():
    W = np.array([[0, 1, 0], [1, 0, 2], [0, 2, 0]], float)
    Lp = cc.laplacian(W)
    assert np.allclose(Lp.sum(1), 0)
    ev = np.sort(np.linalg.eigvalsh(Lp))
    assert ev[0] == pytest.approx(0, abs=1e-12) and ev[1] > 0
