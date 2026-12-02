# Re-review of revised POST-SINGULARITY-01

Independent re-reviewer. Checks run: `pytest -q` (93 passed); `validate_results.py` (static checks 0 problems; 20 artifacts, 0 mismatches); `validate_publication.py publication/manuscript.md` (33/33). I downloaded the Epoch file from its origin URL, and its sha256 matches `data/sources.json` (4b92ab83…). I also re-read the Root abstract on rand.org.

## Resolution table

| ID | Finding | Status | Evidence |
|---|---|---|---|
| A-C1 | Institutions beat the technology curve | RESOLVED | §12/§14 now say the technology shape "matters most" (16×) and give institutions as an ordering (21.9→10.0 vs 20.6). |
| A-M1 | k_min 7 / 83% | RESOLVED | e06 `k_min`=9 from the exact recursion (`forgiving_values`), V_C−V_D −3.39/+19.89; MC 79%; §7 and spec line 105 match. |
| A-M2 | Liability fine missing from P | RESOLVED | `governance.evaluate` has `fine_persists`; §11 reports 0.901 vs 0.983. |
| A-M3 | "Two rates" / finish-line claim | PARTIAL | "Ratio" removed; comparative statics stated as persistence vs c/v₀ in §7. §1 still says removing the finish line "turns a race that unravels" into a sustainable game. No terminal benchmark is computed, and §7 itself says RAND already has indefinite repetition. |
| A-M4 | Hybrid construction / hidden assumption | RESOLVED | §7 and spec M3: a·τ is created every round "whatever the players do", and streams pay after the game ends. The linearity check is labelled as non-independent. |
| A-M5 | μ omitted | RESOLVED | §3 adds μ=0 and the start-point condition; "stronger depreciation would remove it too". |
| A-M6 | Threshold crossing reported as blow-up | PARTIAL | A robust detector (1e100 before t=1440) has been added and the 5 mismatches lie within 0.01. The ρ=0.995 network is still flagged `blowup: true`. §3 still says "blew up in finite time". `integrate_network` still counts `not sol.success` as diverged. |
| A-M7 | E14 signatures built in | RESOLVED | §10 paragraph and F04 note say they are "assumptions … not model outputs". |
| A-m1 | Stag hunt needs A>B; test | RESOLVED | §4 text; `test_rand_full_classification_including_a_less_than_b`. |
| A-m2/m3/m5/m6/m7 | Gap growth, monopoly wording, d, canonical PD, gap at 120 | RESOLVED | §8 "durable concentration", "gradual"; §7 "perfect detection", "canonical"; §12 "after ten years". |
| A-m4 | Frequent rounds ρ | RESOLVED | Hazard-based δ=0.973 in e11. |
| A-m8/m9 | hybrid_threshold=1.0; Euler comment | PARTIAL | The comment is fixed ("forward-Euler … left Riemann"). The regime tolerance is not checked/unchanged. |
| A-m11 | "Every closed form checked symbolically" | PARTIAL | 4 code-vs-symbolic tests have been added, but the claim is still universal (§1, Reproducibility). |
| B-M1 | Root misattributed | RESOLVED | Now cited as opposing work. Minor: it omits Root's cumulative-catastrophe-risk route to cooperation and merges the wonder-weapon factor into the repeated game. |
| B-M2 | Fernández Domingos & Han overstated | RESOLVED | §7 says the pre-registered hypothesis was not supported and the effect is exploratory. |
| B-M3 | E13 unpublishable | RESOLVED | Uses the official file with a verified checksum; bootstrap and "spread is a finding" dropped; median and 10–90% range reported. |
| B-M4 | Novelty / precedents | RESOLVED | Aghion–Harris–Howitt–Vickers [12], Green–Porter [13] and Han et al. [19] cited; "modest" contribution statement; "main analytical result" removed. |
| B-M5 | Over-generalised conclusions | RESOLVED | See A-C1. |
| B-m1/m2/m4/m5/m6/m7/m8 | METR, Jones–Tonetti, Baker caveat, Davidson headline, "explored", Srikanth, "offers one parameterisation" | RESOLVED | All present in the text. The Harack infrastructure caveat is still absent (trivial). |
| B-m3 | "Every source checked against publisher" | PARTIAL | Reproducibility discloses abstract-only checks. §9 still says "every source checked against its publisher", and the ledger has 13 V-abs. |
| C-C1 | Stale figures/notebooks | RESOLVED | Timestamps are 11:39–11:40, after the scripts. Static check verifies notebook embeds and figure input hashes (0 problems). |
| C-M1 | Chicken SPE | RESOLVED | Now raises; tests for chicken and stag hunt. |
| C-M2 | B4 end-point | RESOLVED | `sat_end` used; q_mean tail −2.35; test added. |
| C-M3 | Untested modules | RESOLVED | `tests/unit/test_modules.py` covers all five modules plus code-vs-symbolic checks. |
| C-M4 | E13 inference | RESOLVED | Bootstrap not reported; AIC docstring "NOT a test" and AIC unused in the article; negative lags flagged. |
| C-M5 | Garbage exponents; dt sweep | PARTIAL | dt sweep now covers depreciation and delay. `saturation` is masked to None, but `energy_and_saturation.late_local_exponent` = −86.7 is still stored. |
| C-M6 | Lockfile / checksum | RESOLVED | `requirements.lock`; sha256 is asserted by the validator. |
| C-m1/m3/m8 | (d−f) formula; NB04 "two to four"; multistart | RESOLVED | Exact recursion; NB04 says "1.2 and 4"; 4-start L-BFGS-B. |
| C-m4 | Solver failure = diverged | UNRESOLVED | `growth.py:197`. |
| Fig: F17, F09 size, F04, hard-coded notes | | RESOLVED | F17 HHI axis is labelled "floor 0.5" and the title reads "Peak of mean"; F09.svg is 31 KB; the legend no longer overlaps; notes are formatted from data. |
| D-M1 | Drafting notes | RESOLVED | No "draft/reviewer/build environment" left in the manuscript. |
| D-M2 | Overclaiming conclusion | RESOLVED | §14/§15 rewritten. |
| D-M3 | Premise 2 advocate | RESOLVED | §3 "wager" paragraph. |
| D-M4 | Closing triad | UNRESOLVED | §15's last paragraph is unchanged, including "access to intelligence is no longer scarce". |
| D-M5 | Unverified figure | RESOLVED | Official data. |
| D-minor | Count, notation, Kronecker, gloss, F09 scale, B1=119, B3 no tip, thumbnail | RESOLVED | 𝒯, π/ε, γ_L used; thumbnail is F01. Section order (§9 placement) is UNRESOLVED. |

## New issues

**Major**
- **F09 annotation is wrong.** `generate_figures.py:262` places "restraint unsustainable" at (γ=0.005, half-life 21). At that point δ* = 1 − 75(ln2/21+0.01)/36 ≈ 0.91 < 0.941, so the label sits in the *sustainable* region, below and left of the orange line. The colour there (~0.9) agrees. This is Figure 6, a headline exhibit. Move the label to the upper right.

**Minor**
- §10 says B4 shrinks the peak adaptation gap "from about 27". 27 is B2's value. B4's own unconstrained counterpart, B3, is 28.6 (e14). Say "about 29", or name B2.
- §10 says Epoch's ~3-month estimate comes "from a different window and method". The new data file is the one that accompanies Emberson [27] (`sources.json`), so the 5.7- vs 3-month difference is mainly one of *method* on the same data. Say so and explain briefly, because the reader will otherwise assume the article contradicts Epoch.
- §3 "blew up in finite time" (see A-M6), and the universal "every closed form checked symbolically" (§1, Reproducibility).
- §7's Root summary omits the catastrophe-risk cooperation result, which is the part of Root closest to the article's thesis.

I found no number mismatches between the article and the results JSON. I checked E02, E05, E06, E07, E09 (32%→21%, −39%, 4%), E10 (134/145), E11, E12 (21.9/10.0/20.6/16×/3×), E13 and E14 (0.66, 81, 0.07, 0.33, 0.04, 119).

## Updated scores

| Dimension | Before | Now | Justification |
|---|---|---|---|
| Mathematical correctness /200 | 138 | **176** | k_min, liability, μ and hybrid construction fixed; the §1 finish-line claim and the blow-up wording are still loose. |
| Research integrity /150 | 108 | **136** | Root, Fernández Domingos & Han, precedents and E13 fixed with verified official data; §9 "every source" and the Epoch comparison framing remain. |
| Experimental design /150 | 96 | **126** | Invalid bootstrap removed, B4/chicken fixed, dt sweep, robust detector; solver failure still counted as divergence, one garbage exponent stored. |
| Reproducibility /100 | 74 | **92** | Lockfile, data hash verified against the origin, static staleness checks, 0 digest mismatches; Colab repository still unverified. |
| Original contribution /100 | 55 | **62** | The contribution is unchanged, but it is now scoped honestly against Aghion et al. and Green–Porter. |
| Clarity /100 | 78 | **85** | Drafting notes, notation and heavy maths cleaned up; generic closing triad and §9 placement remain. |
| Opposing evidence /50 | 34 | **44** | Root treated as opposing work, Davidson headline added, Han cited; Root's cooperation route omitted. |
| Figures /50 | 36 | **42** | F17/F04/F09 scale and size fixed; new mislabelled region on F09. |
| Publication readiness /50 | 33 | **44** | Validators pass; the F09 label and the closing paragraph need a final pass. |
| Code and tests /50 | 30 | **44** | 93 tests covering all modules, with code-vs-symbolic checks; minor residual items (solver-failure label, exponent masking). |
| **Total /1000** | 683 | **851** | |

## Recommendation

**Accept after minor revision.** Every critical finding and almost every major finding is resolved, and the E13 data provenance is now strong (checksum verified against the live Epoch file). Before publication:
1. Fix the F09 region label.
2. Correct "about 27" to B3's value.
3. Reword the Epoch comparison as a method difference on the same file.
4. Soften §1's finish-line sentence and §3's "blew up".
5. Replace the closing triad.

No further review round is needed if these are done.
