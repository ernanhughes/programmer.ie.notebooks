# Blog companion notebooks

Companion notebooks for [Programmer.ie](https://programmer.ie/post/) articles.

Book chapters live under `notebooks/<book>/`. Blog posts live here, under
`notebooks/post/`. The rule is:

| Content type | Website path | Notebook path |
| ------------ | ------------ | ------------- |
| Book chapter | `content/books/<book>/<chapter>.md` | `notebooks/<book>/<chapter>.ipynb` |
| Blog post | `content/post/<name>.md` | `notebooks/post/<name>.ipynb` |

**One chapter, one notebook. One article, one notebook.**

Not every article needs a notebook. Political commentary, philosophical
essays and other non-computational articles do not get empty notebooks.

## Naming

The notebook filename matches the article filename:

```
content/post/beyond-agi-post-singularity.md
notebooks/post/beyond-agi-post-singularity.ipynb
```

Hugo permalinks are `/post/<name>/` unless an explicit `slug` or `url`
override exists. Where an override exists, both the source identity and the
public permalink are recorded in the internal migration inventory. No
overrides currently exist under `content/post/`.

Multiple experiments for one article are sections inside that one notebook,
not separate public notebooks. Exceptions need an explicit documented
justification.

## How to run locally

```bash
git clone https://github.com/ernanhughes/programmer.ie.notebooks
cd programmer.ie.notebooks
pip install -r requirements.txt
jupyter lab notebooks/post/<article-name>.ipynb
```

Run cells top to bottom in a fresh kernel. A canonical post notebook must
execute without private repositories, local Windows paths, credentials or
unavailable datasets.

## How to open in Google Colab

Each verified notebook lists GitHub and Colab links in its Programmer.ie
article. The URL pattern is:

```
https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/<article-name>.ipynb
https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/<article-name>.ipynb
```

Verify the default branch is `main` before publishing links.

## Dependencies

Canonical post notebooks depend only on publicly accessible resources.
Preferred stack is NumPy, SciPy, pandas and Matplotlib plus anything already
in the root `requirements.txt`. New heavy dependencies must be documented in
the notebook's setup section.

Do not depend on:

- private repositories
- local Windows paths (`C:\...`)
- secrets or credentials
- unversioned remote data without checksum

## How to report problems

Open an issue at
https://github.com/ernanhughes/programmer.ie.notebooks/issues with:

- article URL
- notebook path
- steps to reproduce
- full traceback
- environment (`python --version`, `pip freeze`)

## How new notebooks are added

1. Write the article under `content/post/<name>.md` in
   `programmer.ie` (draft until publication).
2. Create `notebooks/post/<name>.ipynb` following the presentation standard
   below.
3. Add the association to `notebooks/post/manifest.json` with status
   `ready` only after offline validation and fresh-kernel execution pass.
4. Refresh the website inventory (`data/post_notebooks.json`) via
   `scripts/update_post_notebooks.py`.
5. The article displays GitHub/Colab links automatically once the path is
   inventoried. No manual link editing in the article body.

See `manifest.json` for the machine-readable mapping. Only `ready`
notebooks appear in the index below.

## Notebook presentation standard

1. Article title
2. Author
3. Link to the corresponding Programmer.ie article
4. Introduction
5. Objectives
6. Environment setup
7. Imports and configuration
8. Examples and experiments
9. Results and figures
10. Interpretation
11. Limitations
12. References
13. Reproduction instructions

Use a concise table of contents for longer notebooks. Preserve stable
experiment identifiers (e.g. `E01`–`E14`). Distinguish analytical results,
numerical checks, hypothetical simulations, empirical observations and
speculative interpretation.

## Index

| Article | Description | Notebook | Google Colab |
| ------- | ----------- | -------- | ------------ |
| [Beyond AGI: What Makes Intelligence General?](https://programmer.ie/post/beyond-agi-post-singularity/) | Computational companion: RAND race baseline, continuous payoffs, diffusion and compounding experiments | [notebooks/post/beyond-agi-post-singularity.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/beyond-agi-post-singularity.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/beyond-agi-post-singularity.ipynb) |
| [Activation Functions: What They Do, and What the Folklore Gets Wrong](https://programmer.ie/post/activation/) | Sigmoid to GELU/SiLU: gradient flow vs initialisation, training on spirals, dead units, the softmax + CrossEntropyLoss bug (E01–E04) | [notebooks/post/activation.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/activation.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/activation.ipynb) |
| [Boids: Flocking Without a Grid](https://programmer.ie/post/boids/) | Reynolds' boids built from first principles; rule ablation, noise transition, metric vs topological neighbourhoods (E01–E07) | [notebooks/post/boids.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/boids.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/boids.ipynb) |
| [Neural Cellular Automata: Can a Network Learn the Rules by Watching?](https://programmer.ie/post/nca/) | Learning a CA's rule from observation: exact grading on all 512 neighbourhoods, observation regimes, minimal networks (E01–E04) | [notebooks/post/nca.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/nca.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/nca.ipynb) |

Legacy standalone notebooks (`notebooks/activation.ipynb`, now superseded by `notebooks/post/activation.ipynb`,
`notebooks/asal.ipynb`, `notebooks/faiss.ipynb`, `notebooks/movie_maker.ipynb`,
`notebooks/poisson.ipynb`, `notebooks/pytorch_nn.ipynb`,
`notebooks/raft.ipynb`, `notebooks/smolagents.ipynb`) and the thirteen
`notebooks/post-singularity/*.ipynb` research notebooks remain at their
current paths until migration. See `MIGRATION.md` for the legacy-to-canonical
mapping. They are not listed above because they are not yet at canonical
`notebooks/post/<article>.ipynb` paths.
