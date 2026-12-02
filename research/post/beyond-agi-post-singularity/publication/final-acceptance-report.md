# POST-SINGULARITY-01 — Final acceptance report

Date: 2 December 2026. Status: **draft article ready for author review; not published or deployed.**

## Executive summary

**What was implemented.** A verified literature ledger (32 sources, 3 excluded), a mathematical
specification with SymPy-verified closed forms, a Python package of 10 models, 14 experiments
(E02–E04 share one script), 17 programmatic figures, 13 self-contained executed notebooks, 93
automated tests, and a Hugo article (draft) that builds with the site's pinned Hugo 0.165.0 and
renders its 106 math expressions under MathJax at desktop and mobile widths.

**What the experiments established (mathematical, not empirical).**
- In RAND's structure, the shared cost makes the single condition (0.5−x)(A−B) > c sufficient for the
  full prisoner's-dilemma ordering; otherwise the game is a stag hunt (A > B) or harmony.
- With the terminal prize replaced by a diffusing, compounding stream, the grim-trigger threshold is
  δ* = 1 − c(λ+r−γ)/((0.5−x)v₀): it falls with diffusion and rises with exclusive compounding, one for one.
  Under linear dynamics the stage accounting has no double counting.
- Imperfect monitoring dominates in practice: grim trigger is brittle under false alarms (17% cooperation
  over 200 rounds at 3% false alarms); the shortest deterrent punishment (9 rounds) keeps 79%.
- Aggregate growth, absolute gaps and relative concentration are distinct; any positive linear diffusion
  caps the leader's share below one; leader-dependent compounding tips the symmetric outcome when γ_L > 2d.
- Bottlenecks (saturation, rising difficulty, capped feedback) remove finite-time divergence; delays and
  modest depreciation only postpone it.

**Hypotheses supported:** diffusion lowers and compounding raises the bar for restraint (proposition);
growth ≠ concentration (identity); B1 vs B2 gap signatures differ (simulation; partly by construction).
**Not supported / not tested:** that removing the finish line *per se* enables cooperation relative to a
terminal benchmark (not computed; RAND already uses indefinite repetition); that institutions matter
more than the technology path (E12 shows the reverse for magnitudes); any empirical estimate of λ or γ.
**Uncertain:** premise 2 (distributed singularity). Public evidence is mixed (METR, Althoff et al.); kept as
an explicitly labelled scenario and author's wager.
**Effect on the original argument:** strengthens the continuous-competition framing and the role of
diffusion; weakens claims of novelty (precedents: RAND, Root, Aghion et al. 2001, Green & Porter 1984)
and any implication that the singularity has been demonstrated.

## Empirical findings (E13, descriptive)
Epoch AI official file (sha256 in data/sources.json; 135 models with ECI to Sep 2025): median
open/closed horizontal lag 5.7 months (Jan 2024–Sep 2025; 10–90% range 2.1–14.2), 10.3 in 2024, 4.9 in
2025, 7.5 if only unrestricted licences count; vertical gap 5.9 ECI points (~4.6 months). A lag is not a
diffusion half-life. No causal identification of compounding was possible.

## Validation results
| Item | Result |
|---|---|
| Tests | 93 passed, 0 failed, 0 skipped |
| Experiments | 12 scripts (14 experiments) executed; 20 result artifacts |
| Regression | `validate_results.py`: 0 digest mismatches; 0 static problems (data checksum, notebook embeds, figure input hashes) |
| Notebooks | 13/13 executed from a clean kernel in empty temp dirs (results/notebook_execution.json) |
| Hugo | Built with Hugo 0.165.0 extended + hugo-bookkit v0.6.1 on a minimal copy of the site config/layouts; 0 errors |
| Publication checks | 40/40 (`publication/publication-validation.json`): citations resolve, references linked, figures exist, notebook links resolve to files, no debris, numbers match results, math not escaped |
| Rendering | Headless Chrome, desktop 1366 px and mobile 390 px: MathJax rendered 106 expressions, no raw LaTeX visible |
| Not run | Full-site Hugo build (only a minimal copy was built); live GitHub/Colab links (notebooks not yet pushed) |

## Independent reviews
Four separate reviewer agents (mathematics, research integrity, engineering, editorial) inspected the
artifacts directly; a fifth agent re-checked every critical/major finding after revision. Reports:
`reviews/review-A-mathematics.md`, `review-B-integrity.md`, `review-C-engineering.md`,
`review-D-editorial.md`, `re-review.md`. They are separate model instances, not human peer review.
After the re-review, its remaining items were addressed (§1 claim narrowed, "blow-up" wording, E10
noise exponent removed, §9 ledger wording, F09 label, B3 comparison, Epoch method attribution, Root's
catastrophic-risk route). Not changed by design: the closing triad (preserved at the author's request in
the commission) and §9's position.

## Quality assessment (re-review scores, after the first revision round)
| Dimension | Max | Score |
|---|---|---|
| Mathematical correctness | 200 | 176 |
| Research integrity and citation quality | 150 | 136 |
| Experimental design and validity | 150 | 126 |
| Reproducibility | 100 | 92 |
| Original intellectual contribution | 100 | 62 |
| Clarity and readability | 100 | 85 |
| Treatment of opposing evidence | 50 | 44 |
| Figure quality | 50 | 42 |
| Publication readiness | 50 | 44 |
| Code and test quality | 50 | 44 |
| **Total** | **1,000** | **851** |

The 950 target is **not met**. The largest gap is originality (62/100): the core result is a careful
application of known imitation-lag and repeated-game results to RAND's structure. Raising it needs new
work (e.g. solving the state-dependent dynamic game with leadership reversals, or estimating λ from
exclusive-revenue data), not editing.

## Acceptance gates
| Gate | Verdict | Evidence / condition |
|---|---|---|
| G01 Literature | PASS | Ledger verified; 3 excluded; ~half abstract-only, disclosed |
| G02 Mathematics | PASS | SymPy + numerical oracles; review findings resolved |
| G03 Implementation | PASS | All experiments executable |
| G04 Results | PASS | 20 stored artifacts with provenance and digests |
| G05 Testing | PASS | 93/93 |
| G06 Reproducibility | PASS | Deterministic regeneration, lockfile, data checksum |
| G07 Figures | PASS | 17 generated SVG/PNG with input hashes |
| G08 Notebooks | CONDITIONAL PASS | Executed and self-contained; GitHub/Colab links resolve only after the notebooks are pushed |
| G09 Manuscript | PASS | Claims tied to results; assumptions labelled |
| G10 Publication | CONDITIONAL PASS | Minimal-site Hugo build and render pass; full-site build to run locally before un-drafting |
| G11 Review | PASS (disclosed) | Independent agent reviews + re-review; not human peer review |
| G12 Integrity | PASS | No fabricated sources or data; superseded data extract withdrawn and documented |

**Overall recommendation: Ready for author review** (conditional publication readiness once the
notebooks are pushed and a full-site Hugo build passes).
