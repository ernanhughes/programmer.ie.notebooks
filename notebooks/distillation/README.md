# Distillation From First Principles — Chapter Notebooks

This directory contains one executable teaching notebook per chapter of
*Distillation From First Principles*:

- `01-chapter.ipynb` through `42-chapter.ipynb` — one primary notebook per chapter
- `_support.py` — shared helpers for repository-root resolution (local development only)
- `scripts/validate_distillation_notebooks.py` — offline validator (planned)

## Running

From the repository root:

```powershell
python -m jupyter lab notebooks/distillation
```

Then choose a notebook and use **Run All**. Notebooks are designed to run
offline. They are self-contained: all code is inline, no private repository is
required, and no fixed working directory is needed.

Core dependencies are `torch`, `numpy`, `matplotlib`, and `pandas`. No notebook
downloads models, calls remote services, installs packages, or modifies book
chapters or frozen experiments.

## Notebook conventions

Each notebook follows the Retrieval and Language book notebook conventions:

1. All code is self-contained and inline — no dependency on the private book
   repository or any private Python module.
2. Present a minimal executable example of the chapter's mechanism.
3. Run one or more experiments with parameters that can be changed.
4. Show clearly labelled results (actual measurement / deterministic simulation
   / synthetic demonstration).
5. State observed versus not established.
6. Offer a "Try it yourself" exercise.
7. Link back to the relevant book chapter and sections.
8. Include an **Open in Colab** badge near the top.

Every notebook has exactly one clear experimental or educational purpose.
Notebooks are not abbreviated versions of the chapters; they are practical
companions that demonstrate the mechanisms, experiments and applications
discussed in the book.

## Google Colab

Every notebook can be opened directly in Google Colab:

```
https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/distillation/NN-chapter.ipynb
```

Replace `NN` with the chapter number. The default execution path works on a
standard free Colab runtime (CPU, modest memory, no authentication).

## Optional features

Some notebooks include clearly identified optional full-scale reproduction
sections. These are disabled by default and clearly labelled as not reproducing
the original large-scale results.

## Provenance and boundaries

Toy and constructed examples are labelled as such. Reused frozen data is read
only and its provenance is stated in the notebook. Notebooks do not establish
production security, independent replication, or universal performance. Negative
and bounded findings from the book are preserved, not rewritten. Simulations are
labelled as simulations, not as measurements.

## Validation

Each notebook is executed in a fresh kernel from a clean checkout of the public
repository without access to the private source. All mandatory cells must
execute successfully, assertions must pass, and outputs must be sensible.

## Migration ledger

A chapter-by-chapter migration ledger is maintained separately in the private
workspace. It records source files, evidence status, validation results,
publication status, and outstanding limitations for each chapter.
