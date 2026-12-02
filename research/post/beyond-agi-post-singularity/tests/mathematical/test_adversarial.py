"""Adversarial cases required by the commission (section 15.2)."""
import math

import numpy as np
import pytest

from post_singularity import advantage as av
from post_singularity import concentration as cc
from post_singularity import rand_model as rm
from post_singularity import repeated_games as rg


def test_identical_proportional_growth_leaves_concentration_unchanged():
    L0 = np.array([1.0, 2.0, 5.0])
    for t in [1, 10, 50]:
        L = L0 * math.exp(0.07 * t)
        assert cc.hhi(L) == pytest.approx(cc.hhi(L0))
        # absolute differences grow
        assert np.ptp(L) > np.ptp(L0)


def test_all_decline_at_different_rates_concentration_rises():
    L0 = np.array([1.0, 1.0, 1.0])
    rates = np.array([-0.01, -0.05, -0.08])
    L = L0 * np.exp(rates * 20)
    assert L.sum() < L0.sum()
    assert cc.hhi(L) > cc.hhi(L0)


def test_asymmetric_diffusion_can_increase_concentration():
    # participant 0 absorbs from others, others cannot absorb from 0
    W = np.array([[0, 0.2, 0.2], [0, 0, 0], [0, 0, 0]], float)
    X0 = np.array([[1.0], [1.5], [1.5]])
    A = [np.zeros((1, 1))] * 3
    sim = cc.simulate_capability_network(X0, A, W, np.zeros((3, 1)), t_end=30)
    L = sim["X"][:, :, 0]
    assert cc.hhi(L[-1]) > cc.hhi(L[0]) or L[-1, 0] / L[-1].sum() > L[0, 0] / L[0].sum()


def test_one_actor_substantial_lead_symmetric_diffusion_converges():
    g, d = 0.03, 0.05
    sim = cc.simulate_two_player([10.0, 1.0], g, g, d, t_end=300)
    assert sim["p"][-1] == pytest.approx(0.5, abs=1e-3)


def test_compounding_exceeds_diffusion_advantage_grows():
    lam = math.log(2) / 6
    v = av.advantage_flow([0, 36], 100, lam, gamma=lam + 0.05)
    assert v[1] > v[0]


def test_diffusion_exceeds_compounding_advantage_decays():
    lam = math.log(2) / 6
    v = av.advantage_flow([0, 36], 100, lam, gamma=0.02)
    assert v[1] < v[0]


def test_compounding_equals_diffusion_constant():
    lam = math.log(2) / 6
    v = av.advantage_flow(np.linspace(0, 36, 7), 100, lam, gamma=lam)
    assert np.allclose(v, 100)


def test_discounting_exactly_offsets_net_compounding():
    lam, r = 0.1, 0.01
    gamma = lam + r  # k = 0
    assert av.finite_horizon_value(100, lam, gamma, r, 36) == pytest.approx(3600)
    assert av.infinite_horizon_value(100, lam, gamma, r) is None


def test_infinite_integral_diverges():
    assert av.infinite_horizon_value(100, 0.1, 0.2, 0.01) is None
    assert av.modified_rand_margin(0.2, None, 10) == math.inf


def test_connected_graph_synchronises_absolute_capabilities():
    A = np.array([[0.02]])
    W = np.array([[0, 0.1, 0.0], [0.1, 0, 0.1], [0.0, 0.1, 0]])
    cond = cc.synchronisation_condition(A, W)
    assert cond["synchronises"]
    X0 = np.array([[1.0], [3.0], [6.0]])
    sim = cc.simulate_capability_network(X0, [A] * 3, W, np.zeros((3, 1)), t_end=200)
    X = sim["X"][:, :, 0]
    spread0 = np.ptp(X[0]) / X[0].mean()
    spread = np.ptp(X[-1]) / X[-1].mean()
    assert spread < 1e-3 * spread0


def test_weak_diffusion_does_not_synchronise_absolute_differences():
    A = np.array([[0.2]])
    W = np.array([[0, 0.01, 0.0], [0.01, 0, 0.01], [0.0, 0.01, 0]])
    cond = cc.synchronisation_condition(A, W)
    assert not cond["synchronises"]
    # absolute differences grow even though shares converge (relative != absolute)
    X0 = np.array([[1.0], [3.0], [6.0]])
    sim = cc.simulate_capability_network(X0, [A] * 3, W, np.zeros((3, 1)), t_end=60)
    X = sim["X"][:, :, 0]
    assert np.ptp(X[-1]) > np.ptp(X[0])
    assert cc.hhi(X[-1]) < cc.hhi(X[0])


def test_disconnected_graph_prevents_global_synchronisation():
    W = np.array([[0, 0.5, 0, 0], [0.5, 0, 0, 0], [0, 0, 0, 0.5], [0, 0, 0.5, 0]], float)
    assert cc.algebraic_connectivity(W) == pytest.approx(0.0, abs=1e-12)
    X0 = np.array([[1.0], [2.0], [5.0], [6.0]])
    sim = cc.simulate_capability_network(X0, [np.zeros((1, 1))] * 4, W, np.zeros((4, 1)), t_end=200)
    X = sim["X"][-1, :, 0]
    assert X[0] == pytest.approx(1.5, abs=1e-6) and X[2] == pytest.approx(5.5, abs=1e-6)


def test_aggregate_growth_accelerates_without_concentration():
    # identical superexponential growth for all participants
    L0 = np.array([1.0, 2.0, 3.0])
    t = np.linspace(0, 5, 50)
    scale = (1 - 0.1 * t) ** -2  # common superexponential factor
    L = L0[None, :] * scale[:, None]
    H = cc.hhi(L)
    assert np.allclose(H, H[0])
    growth = np.diff(np.log(L.sum(1)))
    assert np.all(np.diff(growth) > 0)


def test_concentration_increases_without_aggregate_growth():
    L0 = np.array([5.0, 5.0])
    L1 = np.array([7.0, 3.0])
    assert L1.sum() == L0.sum() and cc.hhi(L1) > cc.hhi(L0)


def test_cooperation_sustainable_perfect_but_fails_imperfect():
    p = rm.StagePayoffs(R=3, S=0, T=5, P=1)
    delta = 0.6
    assert delta >= rg.cooperation_threshold(p)
    assert delta < rg.noisy_grim_threshold(p, detect=0.6, false_alarm=0.1)


def test_equal_proportional_improvement_two_player():
    sim = cc.simulate_two_player([3.0, 1.0], 0.05, 0.05, 0.0, t_end=50)
    assert np.allclose(sim["p"], 0.75)
    assert sim["gap"][-1] > sim["gap"][0]
