# Mathematical specification — POST-SINGULARITY-01

Every closed form below is verified symbolically in `tests/mathematical/test_symbolic.py` and,
where an oracle exists, numerically in `tests/unit` and `tests/mathematical/test_adversarial.py`.
Equations are model statements with stated domains. None is a universal law.

Units: time in **months**; rates (λ, γ, r, g, d, κ) per month; advantage flow v in utility units
per month; F, c, A, B in utility units; δ dimensionless per decision round of length τ months.

Evidence labels used throughout: **identity** (algebraically exact), **proposition** (derived
under stated assumptions), **numerical demonstration** (verified by computation for this
specification), **simulation** (stochastic or parametric exploration), **empirical** (data).

---

## M1. RAND game (faithful reproduction) — identity

Variables: A > 0 first-mover payoff, B > 0 second-mover payoff, x probability a Baseline player is
first against an Accelerator (RAND assumes x ∈ (0, ½)), c > 0 shared risk cost paid by both when
at least one accelerates.

Stage payoffs (row player; C = Baseline, D = Accelerate):
R = ½(A+B), S = xA+(1−x)B−c, T = (1−x)A+xB−c, P = ½(A+B)−c.

Identities: T−R = (0.5−x)(A−B)−c; R−P = c; P−S = (0.5−x)(A−B).

**Proposition M1.1.** With c > 0: T > R ⟹ T > R > P > S (prisoner's dilemma). With
0 < (0.5−x)(A−B) < c: R > T > P > S (stag hunt; RAND's "coordination game"). With (0.5−x)(A−B) < 0:
R > T and S > P (harmony; RAND's "Pareto-optimal game"). Tested on random draws including A < B.
*Proof:* R−P = c > 0 and P−S = (T−R)+c. ∎ Verified exhaustively on 100,000 random draws (E01).

**Remark.** The unilateral condition is sufficient for a PD *because of RAND's shared-cost
structure*. In extensions where mutual acceleration costs c₂ > c₁ (superadditive risk),
P−S = (0.5−x)(A−B) − c₂ + c₁ can be negative while T > R, giving chicken. Classification must
therefore use the full ordering (implemented in `classify_symmetric_2x2`).

## M2. Discounted technological advantage — identity

dv/dt = (γ−λ)v, v(0) = v₀ ⟹ v(t) = v₀e^{(γ−λ)t}.
F_H = ∫₀^H v₀e^{kt}dt = v₀(e^{kH}−1)/k, k = γ−λ−r; F_H = v₀H at k = 0.
F = lim F_H = v₀/(λ+r−γ), valid iff γ < λ+r.

Domains: v₀ > 0, λ > 0, γ ≥ 0, r ≥ 0, H ≥ 0. Regimes: diffusion-dominant γ < λ; persistent γ = λ;
compounding-dominant λ < γ < λ+r; **model divergence** γ ≥ λ+r (no finite infinite-horizon value;
this is a breakdown of the linear specification, not infinite real-world value).
Numerical stability: (e^{kH}−1)/k computed with `expm1`, and by its Taylor series when |kH| < 1e−8.

**Diffusion-adjusted RAND condition (proposition, under the explicit assumption that F replaces
A−B):** (0.5−x)·v₀/(λ+r−γ) > c.

**Mandatory example (E02, independently recomputed; quadrature error < 1e−9):**
v₀ = 100/month, half-life 6 → λ = 0.11552/month, r = 0.01, H = 36.

| γ | v(0) | v(6) | v(12) | v(18) | v(24) | v(36) | F_H undisc. | F_H disc. | F (∞, disc.) | net timescale |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 100 | 50.0 | 25.0 | 12.5 | 6.25 | 1.56 | 852.1 | 788.0 | 796.7 | half-life 6.0 mo |
| 0.03 | 100 | 59.9 | 35.8 | 21.5 | 12.8 | 4.60 | 1115.5 | 1013.2 | 1046.9 | half-life 8.1 mo |
| 0.14 | 100 | 115.8 | 134.1 | 155.4 | 179.9 | 241.4 | 5775.6 | 4724.6 | undefined (γ > λ+r) | doubling 28.3 mo |

The seed draft's "866" equals 100/λ: undiscounted and infinite-horizon. Its 36-month labels were
wrong; its γ = 0.03 discounted value (1,013) and v(36) values (1.6, 4.6) agree with ours.

## M3. Repeated game and the hybrid threshold

Grim trigger, perfect monitoring (identity): U_C = R/(1−δ), U_D = T + δP/(1−δ);
cooperation sustainable iff δ ≥ δ* = (T−R)/(T−P) = q/(q+p), q = T−R, p = R−P.

**Hybrid (proposition).** Decision rounds of length τ. In every round an exclusive advantage flow of
size a·τ is created whatever the players do (as RAND's A and B are fixed), and acceleration changes only
its allocation, assigned as in RAND (first with probability ½ under
symmetric play, 1−x when accelerating against restraint); risk cost c = c_rate·τ to both whenever
either accelerates. Payoff = PV of own exclusive streams minus PV of costs. Then with
v₀ = aτ and F = v₀/(λ+r−γ):
q = (0.5−x)F − c, p = c, δ* = 1 − c/((0.5−x)F)  (when q > 0; δ* = 0 if q ≤ 0).
∂δ*/∂λ = −c/((0.5−x)v₀) < 0 and ∂δ*/∂γ = +c/((0.5−x)v₀) > 0 (SymPy). δ* → 1 as γ → λ+r.
Per-round discount factor δ = ρ e^{−rτ} (ρ continuation probability) — consistent with the
continuous discount rate r used in F provided streams already created continue to pay after the
interaction ends (assumed). The accounting check below confirms the implementation of the
superposition argument; it is not independent evidence. The headline claim is the comparative static
(∂δ*/∂λ < 0, ∂δ*/∂γ > 0, equal magnitude); no terminal-race benchmark threshold is computed.

**No double counting (numerical demonstration).** Because dv/dt is linear, streams created in
different rounds superpose. Booking each stream's PV to the round that created it equals the
explicit integral of the summed stock (relative error ≤ 1e−15 across random action histories,
E05). Durable advantages are therefore counted once.

**When the reduced form fails.** If compounding saturates or depends nonlinearly on the size of
the lead, superposition fails. E05 shows a logistic cap reducing the effective PV multiplier from
39.2 to 26.3 (cap 300) or from 181 to 46 (γ = 0.12, cap 300). State dependence of the form "only the
leader compounds" does not change a single deviation's value (the deviator stays ahead), so the
remaining state-dependent case of interest — leadership reversals — requires the dynamic game,
left as further work.

Scale invariance: v₀ and c both scale with τ, so δ* is independent of τ while δ = ρe^{−rτ}
rises as τ falls. Faster decision cycles help **only if** monitoring keeps pace (see M4).

## M4. Imperfect monitoring — proposition

Public signal: "defection" with probability d if someone defected, f if both cooperated. Grim
trigger on signals:
V_C = R + δ[(1−f)V_C + fV_P], V_D = T + δ[(1−d)V_C + dV_P], V_P = P/(1−δ).
V_C ≥ V_D ⟺ δ(d−f)p/(1−δ+δf) ≥ q ⟺ δ ≥ q/((d−f)p + q(1−f)) (SymPy). Reduces to q/(q+p) at d = 1,
f = 0. Expected cooperative duration under grim trigger = 1/f rounds.
Forgiving k-round punishment (exact, false alarms on path included): W_k = P(1−δ^k)/(1−δ) + δ^kV_C,
V_C = R + δ[(1−f)V_C + fW_k], V_D = T + δ[(1−d)V_C + dW_k]; deters iff V_C ≥ V_D. E06: k_min = 9
(V_C−V_D = −3.4 at k = 8, +19.9 at k = 9); simulated cooperation 79%. (An earlier heuristic gave 7.)

## M5. Nonlinear single-stock growth — identity

dK/dt = κK^{1+φ}, K(0) = K₀ > 0. φ = 0: K₀e^{κt}. φ ≠ 0: K(t) = [K₀^{−φ} − φκt]^{−1/φ};
φ > 0: formal divergence at t* = K₀^{−φ}/(φκ); φ < 0: polynomial growth. Verified symbolically and
against LSODA (rtol 1e−10) to 1e−6 relative.
Empirical diagnostic: local exponent e = d ln g / d ln K with g = d ln K/dt equals φ in the pure model.

## M6. Constraints (E10) — simulation

dK/dt = κ R K·min(K^{φ_eff}, fb_max)·(1−K/K_cap) − μK, φ_eff = φ − s ln(K/K₀), with optional delay
K(t−τ_e). RK4, dt = 0.01 (delay case: Euler on the same grid); dt-sensitivity checked (saturation
case unchanged to 1e−9 across dt ∈ {0.05, 0.01, 0.002}). Divergence is reported when K > 1e9, never clipped.

## M7. Innovation network (our specification) — proposition + numerical demonstration

dK_i/dt = b_iR_i ∏_j K_j^{β_ij} − μ_iK_i. Symmetric case K_i = K: dK/dt = bRK^{Σβ} − μK, i.e. M5
with 1+φ = Σ_jβ_j: divergence iff Σβ > 1 (μ = 0, R constant) — **proposition**, validated (t_stop
matches t* within 0.2% for Σβ = 1.2, 1.5).
Heterogeneous β ≥ 0, μ = 0: in 400 random 6-sector networks, robust blow-up (K > 1e20 before t = 400
AND K > 1e100 before t = 1440) coincided with ρ(β) > 1 in 98.75% of cases and in 100% of the 351 cases
with |ρ−1| > 0.1; all 5 disagreements have |ρ−1| < 0.01 — **numerical demonstration only**.
With μ > 0 the symmetric case diverges iff Σβ > 1 AND bRK₀^{Σβ−1} > μ. Heuristic support: a blow-up ansatz K_i ∝ (t*−t)^{−a_i} requires
(β − I)a = 1 with a > 0. **This is not Davidson et al.'s model or theorem.**

## M8. Relative concentration — identity

p_i = L_i/Q, Q = ΣL_i, H = Σp_i². Bounds 1/N ≤ H ≤ 1.
dH/dt = (2/Q)Σ_i (p_i − H) dL̇_i (SymPy, N = 4; finite differences). Linear in L̇, hence additive
decomposition by source (recursive, diffusion, exogenous, constraints). E08 identity error vs
numerical derivative ≤ 1.4e−5.
Counterexamples (tests): equal proportional growth leaves H unchanged while absolute gaps grow;
all-decline at different rates raises H; one-way diffusion raises H; aggregate superexponential
growth with constant H; concentration rising with constant Q.

## M9. Two participants — identity + proposition

L̇₁ = g₁L₁ + d(L₂−L₁), L̇₂ = g₂L₂ + d(L₁−L₂).
ṗ = (g₁−g₂)p(1−p) + d(1−2p); Ḣ = 2(2p−1)ṗ (SymPy).
Equilibrium (Δ = g₁−g₂ ≠ 0, d > 0): p* = [(Δ−2d) + √(Δ²+4d²)]/(2Δ) ∈ (0,1); dṗ/dp|_{p*} = Δ(1−2p*) − 2d < 0
(stable). d = 0, Δ > 0: p → 1. **Any positive linear diffusion bounds the leader's share below one
even as the absolute gap grows without limit.**

**B3 tipping (proposition, SymPy):** with g₁−g₂ = 2γ(2p−1) (leader-biased compounding),
ṗ = (2p−1)[2γp(1−p) − d]; the symmetric state is unstable iff γ > 2d, after which stable shares
satisfy p(1−p) = d/(2γ). E14's sweep shows the transition near γ/d = 2.

## M10. Network stability — proposition (restricted)

Ẋ = [I_N ⊗ A − 𝓛 ⊗ I_m]X + U, symmetric 𝓛 of a connected graph with eigenvalues 0 = ℓ₁ < ℓ₂ ≤ …
Diagonalising 𝓛: the uniform mode evolves with A; mode k with A − ℓ_kI. Absolute differences
decay iff α(A) < ℓ₂, where α(·) is the spectral abscissa (max real part), **not** the spectral radius
(which is non-negative and wrong for continuous-time stability). Tested: synchronises when the
condition holds; disconnected graphs (ℓ₂ = 0) never synchronise globally; when the condition fails
absolute differences grow while shares converge. Not valid for heterogeneous A_i, nonlinear f_i,
asymmetric W, persistent asymmetric forcing u_i, or relative concentration.

## M11. Externalities — illustrative model

Private: U_k = b_ka_k − ½κa_k² − θ_k(h_ka_k + s_kΛP(a)); social: W = Σ(b_ka_k − ½κa_k²) − Σh_ka_k − ΛP(a);
P(a) = 1 − e^{−ηΣa}. Strict concavity in own action ⇒ unique best response (bisection on the FOC);
Nash by best-response iteration; social optimum by multistart bounded L-BFGS. Tail risk: CVaR₅% over 20,000
Monte Carlo draws (lognormal uncertainty on b and h, Bernoulli catastrophe).

## M12. Adaptation — conceptual model

G = T − S; Ṡ = η[T−S]₊ + β I_S, I_S = min(T, cap). Welfare proxy ∫e^{−rt}(T − ωG₊²)dt. Indices are
conceptual and unmeasured.

## M13. Frameworks B1–B4 (E14) — simulation

Euler–Maruyama, dt = 0.25 month, geometric noise σ = 0.02, 200 seeds; parameters shared across
frameworks (`FrameworkParams`). Only qualitative signatures are interpreted.


## M14. Governance (E11)

Per-round δ = exp(−(h + r)τ) with a per-month end hazard h (so ρ rescales with τ). Liability: expected
fine fine_rate·τ·d per round of detected acceleration, charged in T and, by default, also in P
(a third-party regime keeps enforcing after collapse); the `fine_persists=False` variant charges it only
to a unilateral deviator. Results differ materially (δ*_noisy 0.901 vs 0.983), so both are reported.
