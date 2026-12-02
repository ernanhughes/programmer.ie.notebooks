# Review A: Mathematical correctness (POST-SINGULARITY-01)

Reviewer: independent (did not author). Scope: manuscript.md, mathematical-specification.md, src/, experiments/, results/, tests/. `pytest -q`: 73 passed. Scratch checks are in /tmp/revA (not part of the package).

## Summary verdict

The core algebra is sound. I re-derived the RAND identities, F and F_H, the grim-trigger and imperfect-monitoring thresholds, the two-player share equilibrium, the B3 tipping condition, the HHI identity, the spectral-abscissa condition and the single-stock closed form, and all of them are correct. The table and threshold numbers reproduce. The problems are in a few places where a conclusion goes beyond what the mathematics supports:
- One numerical claim is wrong: the forgiving punishment length should be 9 rounds, not 7.
- One policy conclusion depends on a modelling inconsistency: the liability fine is missing from the punishment payoff.
- One headline implication is contradicted by the package's own E12 numbers.
- The central "two rates" claim is phrased more strongly than the threshold formula allows.

These can all be fixed, and most fixes are textual.

## Findings

### Critical

**C1. "Institutional responsiveness changed outcomes more than the shape of the technology curve" is contradicted by E12** (manuscript §14 "Fourth"; §15 "largest welfare effects come from how fast institutions adapt").
- Evidence (results/e12/adaptation.json, slow institutions): changing the technology curve from linear to exponential raises the maximum gap from 1.36 to 21.9, a 16× change. Quadrupling η lowers it from 21.9 to 10.0, about 2.2×.
- Welfare is not comparable across curves, because T enters the welfare measure. So there is no basis for "largest welfare effects" either.
- Fix: delete both sentences. Replace them with: "for a given technology path, faster institutional response cuts the gap more than resource-limited AI assistance does".

### Major

**M1. The forgiving-punishment length is wrong: k_min is 9, not 7, so the reported "83%" belongs to a strategy that is not an equilibrium** (experiments/e06_verification.py `k_min`; spec M4 last line; manuscript §7 "seven rounds here … 83%").
- The code's condition `d·p·Σ_{j=1}^k δ^j ≥ q` is a heuristic, not an "iff". It uses d where d−f belongs. It also treats the cooperative continuation as worth R per round, although false-alarm punishments also happen on the equilibrium path.
- Exact recursion: V_C = R + δ[(1−f)V_C + fW_k], W_k = P(1−δ^k)/(1−δ) + δ^kV_C, V_D = T + δ[(1−d)V_C + dW_k].
- With δ = 0.94, d = 0.8, f = 0.03, I get V_C − V_D = −28.9 at k = 7, −3.4 at k = 8 and +19.9 at k = 9.
- At k = 9 the simulated cooperation rate is 79%, not 83%.
- Fix: use the exact recursion, report k = 9 and about 79%, and change the spec's "iff" accordingly.

**M2. The liability result rests on an inconsistent stage game** (src/post_singularity/governance.py `evaluate`).
- The docstring says `p = c_private`, but the code sets P = −c, so the fine is charged only to a unilateral deviator and never during mutual acceleration.
- Under grim trigger, the punishment phase is open acceleration, so a third-party liability regime would fine it too.
- Including the fine in P lowers the noisy threshold from 0.983 to 0.901. That is below the available δ = 0.922, so liability alone would restore restraint.
- This reverses the §11 sentence "Liability fines … not far enough on their own".
- Fix: make the code match its docstring, or state explicitly that fines lapse once the agreement collapses, and report both cases.

**M3. The headline dichotomy is stronger than the formula** (§1 "When diffusion wins … easier"; §15 "ratio of exclusive compounding to diffusion").
- δ* = 1 − c(λ+r−γ)/((0.5−x)v₀) depends on the difference λ+r−γ scaled by v₀/c. It does not depend on a ratio, and it does not depend on the sign of γ−λ:
  - with γ < λ and small c, δ* can be arbitrarily close to 1;
  - with λ < γ < λ+r and large c, q ≤ 0.
- Nothing in the package compares the continuous game's threshold with a terminal or finite-horizon benchmark. `rand_repeated_single_round_condition` is defined but never called. RAND's own repeated game with per-round termination already has indefinite repetition. So "removing the finish line makes cooperation easier" is asserted, not computed.
- Fix: restate the claim as the comparative static (∂δ*/∂λ < 0, ∂δ*/∂γ > 0, equal magnitudes). Replace "ratio" with "the effective persistence 1/(λ+r−γ) relative to c/v₀". Either compute a terminal-race benchmark threshold or drop "easier than with a finish line".

**M4. The hybrid construction is described inconsistently, and one assumption is hidden** (spec M3 "acceleration for τ months creates … a·τ" vs `simulate_linear_lead_accounting`, where a stream of a·τ is created every round, including under (C,C)).
- The reduced form q = (0.5−x)F − c, p = c is correct only for the code's version. In that version restraint creates the same advantage as acceleration, and acceleration only changes who is first.
- If only acceleration created advantage, as the spec's wording says, then R = 0 and R − P = c − F/2, which is a different game.
- The "no double counting" check is valid, but it is an exchange-of-summation identity evaluated with the same state variable. It demonstrates linearity; it is not an independent model check.
- Time units: δ = ρe^{−rτ} is consistent with F's discount rate only if streams continue after the game ends. This is not stated.
- Fix: rewrite M3 and §7 to say that a·τ is created every round and that acceleration changes only the allocation (inherited from RAND's fixed A, B). Also state the post-termination assumption.

**M5. Symmetric-network claim omits μ** (§3: "diverges in finite time precisely when the feedback exponents sum to more than one").
- The displayed equation includes −μᵢKᵢ. With μ > 0, dK/dt = bRK^s − μK diverges iff s > 1 **and** bRK₀^{s−1} > μ, so the outcome depends on initial conditions.
- The same applies to "depreciation … only postpone it" (§3, Fig. 3). My closed form gives t* = ln(κ/(κ−μK₀^φ))/(φμ) = 134.1, which matches E10, but there is no divergence at all when μ ≥ κK₀^φ = 0.05.
- The symmetric reduction also needs equal row sums, equal bᵢRᵢ and μᵢ, and identical K₀.
- Fix: add "with μ = 0 (or bRK₀^{s−1} > μ)" and "for these parameters".

**M6. E07's "finite-time divergence" is really "K > 10²⁰ before t = 400"** (experiments/e07_innovation_networks.py; manuscript §3, "98.5%").
- Two networks with ρ(β) < 1 (0.995 and 0.967) are labelled divergent.
- Re-integrating them to t = 1600 with K_max = 10³⁰⁰ shows no blow-up. The solver succeeds and ln K grows roughly linearly or polynomially; near ρ = 1 the balanced-growth degree is about 1/(1−ρ).
- The other four mismatches have ρ slightly above 1 and are horizon artefacts.
- The 100% agreement for |ρ−1| > 0.1 survives, but the 98.5% figure measures the detector, not the conjecture.
- Symmetric Σβ = 1.05: t_stop = 164 against t* = 200. This is a threshold artefact; the spec reports only the 1.2 and 1.5 cases.
- Fix: call it "threshold crossing", report how agreement varies with t_end and K_max, and add the blow-up diagnostic (solver step collapse or d ln K/dt diverging).

**M7. E14's B1 versus B2 "signature" is built into the model** (src/post_singularity/frameworks.py `incentive_margin`; §10).
- In B1, F = prize·e^{−r·ttt} rises mechanically as the threshold nears. After crossing, q = −c and d = 0 are imposed.
- B4's shrinking adaptation gap (27 → 5.6) follows directly from capping Q at Q_cap = 40.
- Presenting this as "a prediction that distinguishes" the frameworks is acceptable only if the article says that the signatures are assumptions of each framework, not outputs.
- Fix: add that sentence.

### Minor

- m1. §4: the stag-hunt classification needs A > B as well as x < 0.5. With A < B and x < 0.5 the game is harmony. E01's 100,000-draw check tests only "PD ⇔ margin > 0" with A > B fixed, which is a tautology of the classifier, and never tests the stag-hunt claim. Fix: add A > B and test the full classification.
- m2. §8: "the absolute gap grows without bound" needs the dominant eigenvalue (g₁+g₂)/2 − d + √(Δ²/4+d²) > 0. The equilibrium p* and its stability are correct.
- m3. §8, B3: above γ = 2d the stable share is p = ½(1+√(1−2d/γ)) < 1. That is concentration, not monopoly. "Monopoly needs …" should read "durable concentration needs …". The E14 sweep shows only a gradual rise across γ/d = 2 (0.11 → 0.33); "shows the transition where the algebra predicts it" overstates this.
- m4. E11 frequent rounds: ρ is held fixed per round while τ changes, which is inconsistent with a per-month hazard (ρ = e^{−hτ}). The conclusion survives with ρ rescaled (δ = 0.973 against δ* = 0.998), but "does nothing" is a parameter-specific statement.
- m5. §7: "0.84 with a 5% false-alarm rate" holds at d = 1 (at d = 0.8 it is 0.88). State d.
- m6. §7 tournament: it uses the canonical PD (T, R, P, S = 5, 3, 1, 0), not the hybrid stage game. Say so.
- m7. §12: "peak gap" is the gap at t = 120 for exponential T (time_to_peak = horizon). Under exponential T the gap is unbounded. Report "gap at 120 months".
- m8. `hybrid_threshold` returns 1.0 when γ ≥ λ+r. This treats the model's breakdown as a substantive conclusion ("restraint impossible"), which contradicts §5's own caveat. `regime()` (tolerance 1e−12) and `infinite_horizon_value` (strict inequality) also disagree within 1e−12 of the boundary.
- m9. `state_dependent_deviation_gain`: the comment says "exponential-Euler", but the method is explicit Euler (0.06% bias against the linear multiplier). The 1.2–4× overstatement factors depend entirely on cap/G₀ and are illustrative.
- m10. Spec M8 typo: "dL̇_i". Spec M10 / §8 should say "undirected (symmetric) graph".
- m11. §1 says "every equation is checked symbolically"; the forgiving-strategy condition was not checked (see M1).

## Verified correct (by hand and/or code)

- RAND identities T−R, R−P, P−S. With c > 0, T > R implies T > R > P > S, and T > P always holds when (0.5−x)(A−B) > 0. The chicken remark for superadditive cost is right.
- F, F_H and the §6 table (852/788/797; 1,115/1,013/1,047; 5,776/4,725). Net half-life 8.1 months and doubling time 28.3 months.
- Hybrid δ* = 1 − c/((0.5−x)F), and all nine §7 thresholds (0.74/0.80/0.86, 0.86/0.92/0.98, 0.50/0.56/0.62). δ = 0.941. Equal and opposite slopes in λ and γ.
- Imperfect-monitoring threshold, derived independently via V_C − V_P = p/(1−δ+δf). The f = 10% detection cutoff is d > 0.5025.
- Grim survival under false alarms is 16.6%, analytically and in Monte Carlo.
- ṗ, p*, stability, and the example giving p* = 2/3.
- B3 factorisation and instability iff γ > 2d.
- HHI derivative identity.
- Spectral abscissa (not radius) condition for the uniform-Laplacian linear system.
- K(t) closed form and t* = 66.7. Depreciation blow-up time 134.1 (closed form).
- Ansatz (β−I)a = 1; positivity requires ρ(β) > 1 (necessity via the left Perron vector).
- `expm1` with a Taylor branch is stable at k → 0. Divergence is reported, not clipped.
- E06/E11 numbers as computed by the code.

## Score: 138 / 200

- Derivations and closed forms: about 75/80. All are correct; one stated "iff" is not.
- Numerical implementation: about 33/40. The code is sound, but the divergence detector is conflated with blow-up, there is a liability payoff bug, and the forgiving deterrence condition is wrong.
- Fidelity of conclusions to the mathematics: about 30/80.
  - Headline dichotomy and "finish line" comparison: not computed.
  - Institutional-speed claim: contradicted by the package's own data.
  - Liability result: flips under a consistent payoff.
  - Symmetric-network and depreciation statements: omit the μ condition.

Fixing M1–M7 and C1 would put this around 175.
