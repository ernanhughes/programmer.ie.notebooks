# Preservation report (POST-SINGULARITY-04)

Research package untouched except: `publication/manuscript.pre-POST-SINGULARITY-04.md` (baseline copy), `post-singularity-04/` internal docs (this file + change plan, definitions, ledger, literature, book outline, reviews, assessment). No models, experiments, results, tests, figures, evidence ledger, or references.bib modified. No retraining. No new experiment added (jump-process noted as future extension only).

Preserved numbers (tolerance-checked where floating):
- E01: 0 mismatches / 100k (excluding ties).
- E02: 36-mo discounted 788 (g=0), 1013 (g=0.03); quadrature-checked.
- E05: δ* hl6 0.74/0.80/0.86; hl12 0.86/0.92/0.98; hl3 0.50/0.56/0.62; superposition 1e-15 (linear only; logistic 1.2–4× overstatement); tournament: grim ~56%, tft ~75%, generous/WSS ~90% at 5% error.
- E06: perfect 0.80→0.84 at 5% false alarms; 10% false alarms needs detection >50%; 17% (≈33 rounds) grim vs 79% forgiving (9-round exact recursion) at 3% false alarms.
- E07: symmetric Σβ>1 iff divergence (μ=0); 400 nets agree with ρ>1 except within 0.01 (numerical regularity, not theorem).
- E08: Ḣ identity; two-player p*→2/3 at g1=0.06,g2=0.03,d=0.02; tipping γ_L>2d; wording corrected per §20 (unequal fixed rates can persist; leadership compounding only for symmetry-breaking).
- E09: internalising 0→1 cuts accel ~40%, catastrophe 32%→21%, optimum ~4% (shared risk remains).
- E10: saturation/difficulty/capped feedback remove divergence; delay/depreciation postpone (134/145 mo vs 66.7 formal).
- E11: verification + halving diffusion restore (0.64); liability 0.901 only if post-collapse fines persist (else 0.983); caps/sharing/frequency alone insufficient at tested params.
- E12: quadrupling responsiveness 21.9→10.0 (conceptual indices, orderings only).
- E13: median lag 5.7 mo (mean 7.2; 10–90% 2–14; 2024 10.3, 2025 4.9; unrestricted-only 7.5; vertical 5.9 ECI ≈4.6 mo); n=135 (63 open), window Jan24–Sep25, no open release after Jul25; lag≠λ; not used as λ.
- E14: final gaps B1 0.66 / B2 0.03 / B3 0.07 / B4 0.04; B3 tips past γ=2d (0.33 at 0.08/mo); peak adaptation B1 ~119 vs B3 ~29 vs B4 <6; construction-vs-derivation distinction preserved.
- Opposing: Brands, discontinuous-takeoff step-change in γ, misuse-spread risk — all preserved.

Notebook compatibility: canonical `notebooks/post/beyond-agi-post-singularity.ipynb` (POST-NB-02, 138 cells, single embed, E01–E14) remains the companion; no separate structure introduced. Article Reproducibility now single-table with canonical GitHub/Colab links; thirteen legacy `notebooks/post-singularity/*.ipynb` remain for provenance (tracked, published — not deleted). Draft stays draft; unpushed notebook not claimed live.
