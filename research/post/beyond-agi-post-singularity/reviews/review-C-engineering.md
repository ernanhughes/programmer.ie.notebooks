# Review C — Engineering review of POST-SINGULARITY-01 research package

**Verdict: major revision on engineering grounds. Do not publish as-is.** The core numerics are sound and the result digests reproduce exactly. However, the committed figures and all 13 notebooks are stale relative to the current figure script. Five of the ten model modules have no tests at all. There is one logic bug on an untested code path, and one stored result contains an end-point artefact.

## What I ran
- `python3 -m pytest -q`: **73 passed in 2.3 s.**
- `python3 scripts/validate_results.py`: **compared 20 artifacts; mismatches: 0; new: 0** (76 s). The digests of the result blocks reproduce bit-for-bit (Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pandas 3.0.5, mpl 3.11.2, sympy 1.14.0).
- Targeted probes (no package files modified):
  - the chicken-game SPE
  - the B4 end-point margin
  - an L-BFGS-B multistart for the E09 social optimum (30 starts all agree, to 1e-10)
  - a dt-sensitivity check on the delay variant (divergence at 145.55 / 145.34 / 145.30 months for dt = 0.05 / 0.01 / 0.002)
  - the k_min recomputation with (d − f)
  - a diff of the code embedded in each notebook against the repo
  - file-timestamp checks
- Visual inspection of F04, F09, F17; read all `src/`, `experiments/`, `scripts/`.

## Findings

### Critical
**C1. The committed figures and notebooks are stale relative to `scripts/generate_figures.py`.**
- *Evidence:* the script was modified at 11:28:24. `figures/svg/*`, `figures/png/*`, `publication/figure-manifest.json` and all notebooks date from 11:13–11:15. In every notebook, the embedded `FILES` copy of `generate_figures.py` differs from the repo at lines 256/258/263 (F09: `vmin=0` vs `0.5`, plus the colourbar label and note). The committed `F09.svg` does not contain the new note text ("0.941"). The Colab notebooks therefore regenerate a different F09 from the one the article ships.
- *Why it went unnoticed:* `validate_results.py` checks only `results/e*/*.json` digests. It ignores figures, the figure manifest and the embedded notebook code.
- *Fix:* rerun `run_all.py`, `build_notebooks.py` and `execute_notebooks.py`. Then add two checks to `validate_results.py`: (a) embedded `FILES` == repo files, and (b) a hash of each figure's source data plus a hash of the script, stored in the figure manifest.

### Major
**M1. Logic bug: the finite-horizon SPE is wrong for chicken** (`src/post_singularity/repeated_games.py:351-357`).
- When neither action is dominant, the function returns `["C"]*n`. For chicken (T > R, S > P), (C,C) is not a stage Nash equilibrium, so all-C cannot be an SPE.
- Probe: `StagePayoffs(R=3,S=1,T=5,P=0)` gives `['C','C','C']`.
-
- *Fix:* return the stage-NE path, or raise for multiple or mixed equilibria. Add tests for the chicken and stag-hunt cases.

**M2. End-point artefact in the B4 incentive margin** (`src/post_singularity/frameworks.py:220`).
- `q[-1]` is computed with `sat=1.0` rather than the current saturation. In `results/e14/frameworks.json`, B4 `q_mean` jumps from −2.28 to **+9.72** at t = 120.
- F04 does not plot B4, so the artefact is latent. It is still in published data.
- *Fix:* compute `sat` from `L[-1]`.

**M3. Five of ten modules have zero tests:** `frameworks`, `governance`, `externalities`, `adaptation`, `empirical`.
- They drive E09, E11–E14, F04 and F14–F17, including the only empirical result.
- Separately, `tests/mathematical/test_symbolic.py` never imports `post_singularity`. It checks SymPy algebra on formulas retyped into the test, so it cannot catch a code bug. `test_noisy_grim_threshold` re-encodes the same value equations the code uses, which makes it circular for validating the model.
- *Fix:* add unit tests for each module (for example: NE first-order conditions hold, a CVaR sanity check, lag = 0 on identical frontiers, B2 gap mean-reverts), plus at least one symbolic-vs-code test per closed form.

**M4. Invalid inference in E13** (`src/post_singularity/empirical.py:473-485, 488-503`).
- **Bootstrap problem.** Resampling models with replacement and recomputing a running maximum (the frontier) is a bootstrap of an extreme-value statistic, which is inconsistent. The bootstrap mean is 6.17 against a point estimate of 7.08, so the point estimate sits near the top of the reported 95% CI (3.67–8.20). Report it as a sensitivity range, or use a date-block scheme.
- **AIC problem.** `frontier_trend` compares linear and quadratic fits by AIC on 43 points of a cumulative-max step function. Those residuals are strongly autocorrelated, so the AIC gap (82.5 vs 36.7) is not evidence of acceleration.
- **No-op robustness check.** The "strict open" result equals the main result exactly (7.0799), because non-commercial models never set the open frontier.
- **Silent clipping.** Negative lags are clipped to 0 at lines 452 and 469. The daily series is clipped without any flag.

**M5. Results are computed from numerically unstable diagnostics** (`growth.py:142-150`, `e10_constraints.py:29-33`).
- `late_local_exponent` is −97,412,098 for `saturation` and −86.7 for `energy_and_saturation`. These come from log|g| as g → 0 and are noise.
- The dt-sensitivity check is run only on the saturated case, which is trivially converged at the cap. The delay variant uses forward Euler (`growth.py:123-126`) while the other variants use RK4. My check shows it is fine (Δ ≈ 0.25 months), but the package does not demonstrate this.
- *Fix:* mask |g| < eps, report NaN, and run the dt sweep on the delay and depreciation variants.

**M6. No lockfile and no data checksum.**
- `pyproject.toml` has only lower bounds (`numpy>=1.26`), while the bit-identical claim depends on numpy 2.5 / scipy 1.18.
- `data/sources.json` records no sha256 for the transcribed CSV, so even the local extract cannot be integrity-checked.
- *Fix:* add `requirements.lock` (pip-compile or `pip freeze`) and a sha256 of `epoch_eci_extract.csv`. `validate_results.py` should assert the data hash.

### Minor
- **m1.** `e06_verification.py:48,57`: the forgiving-punishment deterrence check uses `detect*p*…`. The correct incentive term is `(detect − false_alarm)`, because a deviation raises the probability of punishment from f to d. k_min stays 7 under these parameters, but the formula is wrong. Also, `simulate_signals` accepts `detect` and never uses it.
- **m2.** `repeated_games.py:570-571`: the comment says "exponential-Euler", but the code is forward Euler with a left-Riemann PV sum. The PV is truncated at 600 rounds, so a divergent γ_lead returns a large *finite* multiplier (γ = 0.2 gives 1.5e59 at 600 rounds and 1.7e117 at 1200) rather than inf. The `cap` factor goes negative if |G| > cap, and x = 0.5 divides by zero.
- **m3.** Notebook 04's interpretation says saturation overstates the linear F "by a factor of two to four". The stored ratios are 1.16, 1.49 and 3.92.
- **m4.** `growth.integrate_network:194-195` labels any solver failure (`not sol.success`) as "diverged". This inflates the ρ > 1 agreement metric, which also depends on K_max and t_end with no sensitivity test. The six disagreements all lie at |ρ − 1| < 0.04.
- **m5.** Silent clipping in several places: `frameworks.py:216` (`np.maximum(…,1e-9)`), `frameworks.py:202` (`max(0, 1−Q/Q_cap)`), `growth.py:162,196` (exponent cap at 600/700), `constrained_rhs:95`. Comments claim they never bind; nothing asserts it.
- **m6.** `adaptation.py:388`: welfare sum includes both endpoints times dt (off-by-one).
- **m7.** `incentive_margin` for B3 ignores state (the γ_eff used is constant), even though the B3 dynamics use γ(2p − 1). The B1 spike in F04 is built into the definition of F (the discounted prize), so it is an assumption, not a finding. The caption should say so.
- **m8.** `externalities.social_optimum`: single-start L-BFGS-B; W is non-concave under module defaults (nΛη² > κ), though not under E09's config. Use multistart.

## Figures
- F03–F17 read from stored results, as claimed.
- **F02** recomputes from `gr.default_network` rather than from stored results. This is disclosed in the manifest.
- Several notes hard-code numbers that should be formatted from the data: F05 "λ = 0.1155", F08 "δ = 0.97 e^(-0.03)", F09 "0.941, v0 = 120, c = 75". These match the data now but will drift.
- **F17 middle panel** draws bars on a y-axis truncated at 0.45 (HHI). This visually exaggerates a 0.50 vs 0.72 difference. Use points, or start the axis at 0.5 (the floor) and label it.
- **F17 right panel** ("Peak adaptation gap", "means over 200 seeds") is the max of the ensemble mean, not the mean of per-run maxima. Fix the label.
- **F04:** the legend overlaps the B2 line.
- **F09.svg** is 1.45 MB (a vector pcolormesh). Rasterize the mesh.

## Notebooks
- All 13 have executed outputs and no error outputs. `notebook_execution.json` shows them all "ok".
- Genuinely self-contained (source and CSV embedded, about 150 KB each, pip fallback); no private dependency.
- The Colab links point to `ernanhughes/programmer.ie.notebooks/.../post-singularity/`, which I could not verify exists.
- They embed a **stale `generate_figures.py`** (C1).

## Scores
| Dimension | Score | Justification |
|---|---|---|
| Experimental design and validity | **96 / 150** | Clean analytical core, with independent quadrature and brute-force checks, explicit evidence typing and honest caveats. Lost points for the invalid bootstrap and AIC in E13, the circular B1/B3 incentive definitions, untested threshold- and K_max-dependent divergence classification, the garbage exponents stored as results, and the chicken SPE bug. |
| Reproducibility | **74 / 100** | Digests reproduce exactly and there is a one-command rerun. Lost points for stale figures and notebooks, validation that skips figures and notebook code, no lockfile, and no data checksum. |
| Figure quality | **36 / 50** | Consistent styling, sourced notes, disclosed clipping. Lost points for F17's truncated bar axis and mislabelled statistic, hard-coded note numbers, the F04 legend overlap, the oversized F09 SVG, and the shipped F09 not matching the script. |
| Code and test quality | **30 / 50** | Readable and well documented, with stable expm1 handling and divergence reported rather than clipped in the core. Lost points because half the modules are untested, the symbolic tests never touch the code, and there are latent bugs (M1, M2, m1, m2) and silent clips. |

**Total: 236 / 350.**
