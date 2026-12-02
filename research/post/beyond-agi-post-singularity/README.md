# POST-SINGULARITY-01 — research package

Reproducible models, experiments, figures and notebooks for **Beyond AGI: Technological
Competition in a Post-Singularity World** (Ernan Hughes, Programmer.ie).

## Layout
- `src/post_singularity/` — models (RAND game, advantage streams, repeated games, growth and
  innovation networks, concentration, externalities, governance, adaptation, empirical lag, B1–B4 frameworks)
- `experiments/e01…e14` — one script per experiment (E03/E04 are produced by `e02_continuous_payoffs.py`)
- `results/` — JSON outputs with config, evidence type and environment; `manifest.json` holds result digests
- `figures/svg`, `figures/png` — F01–F17; `publication/figure-manifest.json` maps figures to sources
- `notebooks/` — 13 self-contained, Colab-ready notebooks (executed)
- `research/` — evidence ledger, literature synthesis, mathematical specification, assumptions/protocol/falsification/limitations, references.bib
- `tests/` — unit, mathematical (SymPy), adversarial
- `publication/` — manuscript copy, checklist, reports

## Reproduce
```bash
pip install -e ".[dev]"            # or: pip install numpy scipy pandas matplotlib sympy pytest nbformat nbclient ipykernel
python -m pytest                   # all tests
python experiments/e05_repeated_games.py   # any single experiment
python scripts/run_all.py          # all experiments + figures + manifest
python scripts/validate_results.py # regenerate in a scratch copy and compare digests
python scripts/build_notebooks.py && python scripts/execute_notebooks.py
python scripts/validate_publication.py <path-to-article.md>
```
Recorded environment: Python 3.13, numpy 2.5, scipy 1.18, sympy 1.14, matplotlib 3.11, pandas 3.0 (Linux).
