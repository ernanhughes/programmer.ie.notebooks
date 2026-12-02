"""Independent symbolic verification (SymPy) of every closed form used in the article."""
import sympy as sp

A, B, x, c, t, H, v0, lam, r, gam, F = sp.symbols("A B x c t H v0 lambda r gamma F", real=True)
delta, q, p = sp.symbols("delta q p", positive=True)


def test_rand_identities():
    R = sp.Rational(1, 2) * (A + B)
    S = x * A + (1 - x) * B - c
    T = (1 - x) * A + x * B - c
    P = sp.Rational(1, 2) * (A + B) - c
    assert sp.simplify((T - R) - ((sp.Rational(1, 2) - x) * (A - B) - c)) == 0
    assert sp.simplify((R - P) - c) == 0
    assert sp.simplify((P - S) - (sp.Rational(1, 2) - x) * (A - B)) == 0


def test_finite_horizon_integral():
    k = sp.symbols("k", nonzero=True)
    expr = sp.integrate(v0 * sp.exp(k * t), (t, 0, H))
    assert sp.simplify(expr - v0 * (sp.exp(k * H) - 1) / k) == 0
    # k -> 0 limit
    assert sp.limit(v0 * (sp.exp(k * H) - 1) / k, k, 0) == v0 * H


def test_infinite_horizon_value():
    a = sp.symbols("a", positive=True)  # a = lam + r - gamma > 0
    expr = sp.integrate(v0 * sp.exp(-a * t), (t, 0, sp.oo))
    assert sp.simplify(expr - v0 / a) == 0


def test_advantage_ode_solution():
    vf = sp.Function("v")
    sol = sp.dsolve(sp.Eq(vf(t).diff(t), (gam - lam) * vf(t)), ics={vf(0): v0})
    assert sp.simplify(sol.rhs - v0 * sp.exp((gam - lam) * t)) == 0


def test_grim_trigger_threshold():
    Rr, Tt, Pp = sp.symbols("R T P", real=True)
    UC = Rr / (1 - delta)
    UD = Tt + delta * Pp / (1 - delta)
    root = sp.solve(sp.Eq(UC, UD), delta)
    assert len(root) == 1
    assert sp.simplify(root[0] - (Tt - Rr) / (Tt - Pp)) == 0
    # q/(q+p) form
    assert sp.simplify(((Tt - Rr) / (Tt - Pp)).subs({Tt: Rr + q, Pp: Rr - p}) - q / (q + p)) == 0


def test_hybrid_threshold_form():
    # q = (0.5-x)F - c, p = c  =>  delta* = 1 - c/((0.5-x)F)
    qq = (sp.Rational(1, 2) - x) * F - c
    expr = qq / (qq + c)
    assert sp.simplify(expr - (1 - c / ((sp.Rational(1, 2) - x) * F))) == 0


def test_hybrid_threshold_monotonicity():
    # delta*(lam) with F = v0/(lam + r - gamma): d delta*/d lam < 0 and d delta*/d gamma > 0 when q > 0
    Fl = v0 / (lam + r - gam)
    ds = 1 - c / ((sp.Rational(1, 2) - x) * Fl)
    d_lam = sp.simplify(sp.diff(ds, lam))
    d_gam = sp.simplify(sp.diff(ds, gam))
    # d delta*/d lam = -c / ((0.5-x) v0) ; d delta*/d gamma = + c/((0.5-x) v0)
    assert sp.simplify(d_lam + c / ((sp.Rational(1, 2) - x) * v0)) == 0
    assert sp.simplify(d_gam - c / ((sp.Rational(1, 2) - x) * v0)) == 0


def test_noisy_grim_threshold():
    d, f = sp.symbols("d f", positive=True)
    Rr, Tt, Pp = sp.symbols("R T P", real=True)
    VP = Pp / (1 - delta)
    VC = (Rr + delta * f * VP) / (1 - delta * (1 - f))
    VD = Tt + delta * ((1 - d) * VC + d * VP)
    sol = sp.solve(sp.Eq(VC, VD), delta)
    target = (Tt - Rr) / ((d - f) * (Rr - Pp) + (Tt - Rr) * (1 - f))
    assert any(sp.simplify(s - target) == 0 for s in sol)


def test_nonlinear_growth_solution():
    K0, kappa, phi = sp.symbols("K0 kappa phi", positive=True)
    K = (K0 ** (-phi) - phi * kappa * t) ** (-1 / phi)
    # the base u = K0^-phi - phi kappa t is positive before t*; substitute a positive symbol
    u = sp.symbols("u", positive=True)
    resid = (sp.diff(K, t) - kappa * K ** (1 + phi)).subs(K0 ** (-phi) - phi * kappa * t, u)
    assert sp.simplify(sp.powsimp(resid, force=True)) == 0
    # spot-check numerically at several (phi, t) points as an independent oracle
    for ph in (0.2, 0.5, -0.3):
        f = sp.lambdify(t, sp.diff(K, t) - kappa * K ** (1 + phi), "math")
        g = sp.lambdify(t, (sp.diff(K, t) - kappa * K ** (1 + phi)).subs({K0: 1.3, kappa: 0.07, phi: ph}), "math")
        assert abs(g(1.0)) < 1e-12
    assert sp.simplify(K.subs(t, 0) - K0) == 0
    tstar = sp.solve(sp.Eq(K0 ** (-phi) - phi * kappa * t, 0), t)[0]
    assert sp.simplify(tstar - K0 ** (-phi) / (phi * kappa)) == 0


def test_hhi_derivative_identity():
    n = 4
    Ls = sp.symbols(f"L0:{n}", positive=True)
    Ld = sp.symbols(f"Ld0:{n}", real=True)
    Q = sum(Ls)
    Hh = sum((Li / Q) ** 2 for Li in Ls)
    dH = sum(sp.diff(Hh, Li) * Ldi for Li, Ldi in zip(Ls, Ld))
    ps = [Li / Q for Li in Ls]
    rhs = 2 / Q * sum((pi - Hh) * Ldi for pi, Ldi in zip(ps, Ld))
    assert sp.simplify(dH - rhs) == 0


def test_two_player_share_dynamics():
    L1, L2, g1, g2, d = sp.symbols("L1 L2 g1 g2 d", positive=True)
    L1d = g1 * L1 + d * (L2 - L1)
    L2d = g2 * L2 + d * (L1 - L2)
    pp = L1 / (L1 + L2)
    pdot = sp.diff(pp, L1) * L1d + sp.diff(pp, L2) * L2d
    target = (g1 - g2) * pp * (1 - pp) + d * (1 - 2 * pp)
    assert sp.simplify(pdot - target) == 0
    Hh = pp ** 2 + (1 - pp) ** 2
    Hdot = sp.diff(Hh, L1) * L1d + sp.diff(Hh, L2) * L2d
    assert sp.simplify(Hdot - 2 * (2 * pp - 1) * target) == 0


def test_two_player_equilibrium_root():
    D, d, pv = sp.symbols("Delta d p", positive=True)
    pstar = ((D - 2 * d) + sp.sqrt(D ** 2 + 4 * d ** 2)) / (2 * D)
    assert sp.simplify((D * pv * (1 - pv) + d * (1 - 2 * pv)).subs(pv, pstar)) == 0


def test_b3_tipping_threshold():
    # B3 share dynamics with g1 - g2 = 2 gamma (2p - 1):
    #   pdot = 2 gamma (2p-1) p (1-p) + d (1-2p) = (2p-1) [2 gamma p (1-p) - d]
    g_, d_, pv = sp.symbols("gamma d p", positive=True)
    pdot = 2 * g_ * (2 * pv - 1) * pv * (1 - pv) + d_ * (1 - 2 * pv)
    assert sp.simplify(pdot - (2 * pv - 1) * (2 * g_ * pv * (1 - pv) - d_)) == 0
    slope_at_half = sp.simplify(sp.diff(pdot, pv).subs(pv, sp.Rational(1, 2)))
    # symmetric equilibrium unstable iff slope > 0 iff gamma > 2 d
    assert sp.simplify(slope_at_half - (g_ - 2 * d_)) == 0
