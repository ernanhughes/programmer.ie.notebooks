# Legacy-to-canonical mapping (POST-NB-01, internal)

This file records verified and candidate relationships between existing
standalone notebooks and Programmer.ie posts. It is the basis for future
migration into `notebooks/post/<article>.ipynb`. Nothing has been moved yet.

Filename similarity alone is not evidence. Each row below was checked by
inspecting notebook cells, article front matter, article body links and the
root `README.md` table.

## Verified filename correspondences (content + name match)

| Legacy path | Article source | Article permalink | Evidence | Proposed canonical path | Recommendation |
| ----------- | -------------- | ----------------- | -------- | ----------------------- | -------------- |
| `notebooks/activation.ipynb` | `content/post/activation.md` — "Activation Functions" | `/post/activation/` | Topic match (activation functions, ReLU/Sigmoid); root README links Activation Functions row to `/notebooks/activation.ipynb` and `/post/activation/`; article contains 6 python blocks. Notebook is code-only, 8 cells, no header link back. | `notebooks/post/activation.ipynb` | MIGRATED (2026-12-14) — canonical notebook rewritten for the updated article (experiments E01–E04, fresh-kernel run, 32/32 article checks). Legacy file kept until inbound links (root README, website `data/chapter_notebooks.json`) are updated |
| `notebooks/poisson.ipynb` | `content/post/poisson.md` — "Fast Poisson Disk Sampling in Arbitrary Dimensions" | `/post/poisson/` | Topic match; root README links Poisson row to `/notebooks/poisson.ipynb` and `/post/poisson/`; article body links the notebook repo. Notebook uses pygame + PIL, depends on `poisson_disk_ca.gif` sidecar. | `notebooks/post/poisson.ipynb` | MIGRATION_REQUIRED (preserve `poisson_disk_ca.gif` asset) |
| `notebooks/raft.ipynb` | `content/post/raft.md` — "RAFT: Reward rAnked FineTuning" | `/post/raft/` | Article body contains explicit `notebooks/raft.ipynb` GitHub link; topic match (reward-ranked fine-tuning, CLIP reward). Notebook depends on `anime_boy.png`, `model.pth`, `data.json` sidecars. | `notebooks/post/raft.ipynb` | MIGRATION_REQUIRED (preserve `anime_boy.png`, `model.pth`, `data.json` if still referenced) |
| `notebooks/pytorch_nn.ipynb` | `content/post/pytorch.md` — "Writing Neural Networks with PyTorch" (published); also `content/post/prompt.md` references activation | `/post/pytorch/` | Notebook cell 0 front matter copy names the PyTorch guide; 37 cells covering feedforward/CNN/RNN/LSTM/transformer/autoencoder/GAN. `pytorch.md` (published, 17 python blocks) is the primary match. Note: `pytorch_nn.ipynb` filename does not equal article id; canonical name must be `pytorch.ipynb`. | `notebooks/post/pytorch.ipynb` | MIGRATION_REQUIRED (rename, verify which article is canonical; `prompt.md` is "Mastering Prompt Engineering", not a match) |

## Name-similar but unverified / weak

| Legacy path | Candidate article(s) | Finding | Recommendation |
| ----------- | -------------------- | ------- | -------------- |
| `notebooks/asal.ipynb` | `content/post/asal.md` — "Automating the Search for Artificial Life with Foundation Models" | Notebook is a Boids + CLIP (`open_clip`, `ViT-B-32`) similarity demo (3 cells). Article is about ASAL (SakanaAI). Topic plausible but no explicit notebook link in article body; external link is `github.com/SakanaAI/asal`, not the notebooks repo. | CANDIDATE — verify article intent before migration to `notebooks/post/asal.ipynb` |
| `notebooks/faiss.ipynb` | `content/post/faiss.md`, `content/post/faiss_db.md` | Notebook is 1 empty code cell (313 bytes). Both articles are FAISS guides (8 python blocks each) but neither links the notebooks repo. Empty notebook is not READY. | BLOCKED — do not migrate empty notebook; create real FAISS companion later as `notebooks/post/faiss.ipynb` or `faiss_db.ipynb` after verifying which article is canonical |
| `notebooks/smolagents.ipynb` | `content/post/smolagents.md` — "Smolagents: A Long List of Example Usage" (28 python blocks); also `content/post/agents.md` (9 blocks, links `github.com/ernanhughes/agents`, not notebooks repo) | Topic match (smolagents `CodeAgent`, `LiteLLMModel`, ollama). No explicit notebooks-repo link in `smolagents.md`. Notebook requires local Ollama (`http://localhost:11434`), not Colab-safe. | CANDIDATE — needs local-LLM dependency rework before `notebooks/post/smolagents.ipynb` |
| `notebooks/movie_maker.ipynb` | `content/post/movie.md` — "Making movies using AI" (4 python blocks) | Notebook is an Ollama chat + story-prompt demo (9 cells, requires local Ollama). Filename does not equal article id (`movie`). No explicit link in article. | CANDIDATE — verify scope, rename to `notebooks/post/movie.ipynb` only if verified |

## Research consolidation (POST-NB-02, not this commission)

| Legacy paths | Article | Proposed canonical | Status |
| ------------ | ------- | ------------------ | ------ |
| `notebooks/post-singularity/01-*.ipynb` … `13-*.ipynb` (13 files) | `content/post/beyond-agi-post-singularity.md` (draft) | `notebooks/post/beyond-agi-post-singularity.ipynb` | CONSOLIDATED — canonical notebook pushed (d954d06); fresh-kernel execution 54/54 cells, 0 errors (2026-12-14); listed in manifest as ready. Legacy `post-singularity/` research package kept intact |

## Compatibility

All legacy paths above are currently tracked in `data/chapter_notebooks.json`
(`activation`, `asal`, `faiss`, `movie_maker`, `poisson`, `pytorch_nn`,
`raft`, `smolagents`) and must remain accessible until migration. Do not
delete or relocate them without updating inbound links and sidecar assets
(`anime_boy.png`, `boids.png`, `data.json`, `model.pth`,
`poisson_disk_ca.gif`, `scripts.db`).

Canonical `notebooks/post/*.ipynb` paths do not exist yet. The public
`manifest.json` is therefore empty. This file is the authoritative
migration backlog.
