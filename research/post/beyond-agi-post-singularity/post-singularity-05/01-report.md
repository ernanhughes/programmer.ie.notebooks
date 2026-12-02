# POST-SINGULARITY-05 report (internal, not for publication)

Date: 2 December 2026. The article stays `draft = true`. Nothing has been committed, pushed or deployed.

## 1. Deliverables and where they are

| # | Deliverable | Location |
|---|---|---|
| 1 | Completed article | `content/post/beyond-agi-post-singularity.md` (generated from `research/post-singularity/publication/manuscript.src.md` by `scripts/build_article.py`) |
| 2 | Recoverable pre-revision baseline | `research/post-singularity/post-singularity-05/manuscript.pre-POST-SINGULARITY-05.md` (Codex PS-04 text, byte copy); Codex's F18/F21/F23 SVGs are in `post-singularity-05/baseline-figures/` |
| 3 | Proposed title and subtitle | §2 below |
| 4 | Word counts | §3 below |
| 5 | Structural change summary | §4 below |
| 6 | Production-debris audit | §5 below; `scripts/editorial_lint.py` |
| 7 | Mathematics and terminology corrections | §6 below |
| 8 | Figure and citation consistency | §7 below |
| 9 | Independent reader reviews | §8 below |
| 10 | Final publication assessment | §9 below |
| 11 | Hugo build results | §10 below |
| 12 | Outstanding blockers | §11 below |
| — | Authorial position ledger update | `post-singularity-05/02-position-ledger-update.md` |

## 2. Title (for author approval; not applied)

The current title, "Beyond AGI: Technological Competition in a Post-Singularity World", describes only Part III. All three independent reviewers said it misdescribes the article. "Post-singularity" also sits awkwardly with the article's own position that the strong singularity is a scenario.

- Recommended: **"Beyond AGI: What Makes Intelligence General?"**, subtitle *Effective intelligence, recursive improvement and the search for digital intelligence*. The subtitle is already used as the article's italic standfirst.
- Alternative that keeps the competition emphasis: **"Beyond AGI: A Singularity Without General Intelligence"**.
- The filename and permalink are unchanged either way.

## 3. Word counts (`wc -w`, whole file including front matter and references)

| Version | Words | Note |
|---|---|---|
| POST-SINGULARITY-01 (commit 831e42e) | 7,342 | |
| POST-SINGULARITY-04 (Codex) | 8,267 | The reviewer's count was 8,347 |
| POST-SINGULARITY-05 | 14,753 | About 13,300 in the body, excluding references |

The article is longer because compressed notes became prose and restored worked examples. All three reviewers suggested cuts or a split. The largest cut would be to split Part III into its own post, which needs the author's authorisation. The smaller cuts identified are:

- the §11 prose, which overlaps the table (about 500 words);
- the side models of the externality and adaptation figures (about 450 words);
- the §15–16 simulation detail (about 350 words).

## 4. Structure

There are 25 thin sections in four parts, regrouped as 21 developed sections:

- **Part I (§§1–5):** strength and the excavator; effective versus general intelligence; amplification; quantity becoming quality; models, algorithms and systems.
- **Part II (§§6–11):** two trajectories; two recursive loops; why a machine would improve itself; human cognition as evidence rather than specification; JEPA; candidate mechanisms.
- **Part III (§§12–18):** the three senses of singularity and the innovation network; RAND; diffusion and compounding; cooperation and false alarms; concentration and externalities; people, organisations and countries; how to tell which world we are in.
- **Part IV (§§19–21):** the experimental microscope; detecting generality rather than declaring it (with the book introduced in one paragraph); conclusion ending on the question.

Explicit links now tie Part III to Parts I–II:

- exclusive compounding \(\gamma\) is defined as the first recursive loop inside one organisation (§7, §14);
- tipping is that loop running faster for the leader (§16);
- the end of §12 and §13 argue that whether full research automation needs generality may decide whether a terminal threshold exists.

## 5. Production-debris audit

- `scripts/editorial_lint.py` flags 13 pattern classes. It found 81 hits in the PS-04 manuscript and finds 0 in the final one. The audit also included full manual reading by three independent reviewers.
- Removed:
  - every instruction addressed to a writer;
  - commission and research identifiers in prose;
  - references to earlier versions;
  - the "fifteenth experiment" remark;
  - experiment IDs in running prose (they remain in figure captions only);
  - the "runs in Google Colab" and "available in one consolidated public notebook" claims;
  - the article-history paragraph in §1.

## 6. Mathematics and terminology corrections

| Commission item | Status |
|---|---|
| 1. Mixture-of-Experiments | Corrected to Mixture-of-Experts. The DeepSeek cost scope now says only what the report says: the official training run, excluding prior research and ablation experiments. It no longer claims that salaries and hardware are itemised. |
| 2. Figure numbering | Figures 1–15 now follow order of appearance; checked automatically. |
| 3. Cross-references | All "Section n" references checked by script and by the reviewers. |
| 4–5. Citation anchors | Every reference is cited, with bidirectional anchors (54/54). RAND is reference [1] again. Drexler, Vinge and Hanson have substantive citations. |
| 6–7. Notation and inline code | All mathematics is LaTeX (\(\) and $$). Long displays are split so they fit a 390 px screen. |
| 8. \(G\) used twice | E(t)/G(t) are retired. The adaptation equation is now in words (Figure 13). |
| Other symbol clashes | Throughput is now \(U = u\,s\,m\,\theta\), avoiding A, S, C and η; research effort is now \(I_i\), avoiding R; \(d\) is explicitly distinguished from \(\lambda\); \(L_i\) is defined; \(x\) is reinterpreted for the no-finish-line case. |
| Units of \(c\) | \(c\) is always a one-off risk cost per decision and \(v_0\) a monthly value flow, so \(\delta^*\) is dimensionless. Figure 9's caption now uses the per-round values (120/month, 75 per round). These are computed from the E05 configuration, a=40 and c_rate=25 per month × τ=3, and are unchanged. |
| 9. Diffusion "prevents" concentration | Corrected: diffusion caps the leader's share below one but allows two-thirds; one-way diffusion raises concentration. |
| 10. Absolute gaps grow | Now conditional on the ecosystem growing. |
| 11. Equality boundaries | Strict inequalities stated; equality is called degenerate. |
| 12–13. Notebook availability and Colab | The notebook is described as unpublished; E07 not yet finishing is stated; no Colab claim. |
| 14. Strong singularity | Three senses are separated; the strong one is "a scenario" and "my wager". |
| 15. Throughput equated with intelligence | Explicitly denied (§1, §3). |

Corrections that were not in the commission:

- **Tournament wording.** Since PS-01 the text said "mutual cooperation 56/75/90%". The stored metric (`coop_rate`) is actually the share of cooperative moves in self-play, in matches of random length (δ=0.95, 5% trembles). The wording is corrected and the numbers are unchanged.
- **Katzke and Futerman.** The year is now January 2025 (arXiv 2501.x), previously given as 2024.
- **Davidson et al.** Their 5% figure applies to "other sectors", not "other research tasks".
- **METR.** The 1.65-month doubling on verifiable tasks is now reported alongside the finding of no obvious overall acceleration.
- **Srikanth et al.** The result is now hedged as a preprint ("the authors report").
- **Hutter (2005).** DOI link added.
- **Removed vertical-gap figures.** The 5.9 index points and 4.6 months were dropped for length; they remain in `results/e13`.

**No historical result was changed.** `validate_publication.py` (34/34 PASS) checks every remaining quoted number against `results/*.json`. A third independent reviewer recomputed:

- the §14 table;
- all nine §15 thresholds;
- the false-alarm thresholds;
- the 17% and 79% figures;
- the harder governance baseline;
- \(p^*\) and the tipping condition.

All matched.

## 7. Figure and citation consistency

**New figures.** All three were generated by `scripts/generate_conceptual_figures.py` in the existing palette and style:

- **F18:** effectiveness versus generality; conceptual.
- **F19:** repeated attempts under independence, correlation and limited reach. This is an analytical teaching example, not E01–E14; the numbers are in `results/teaching/T01_repeated_sampling.json`.
- **F21:** two recursive loops; conceptual.

They replace Codex's F18 and F21, whose originals are kept in `post-singularity-05/baseline-figures/`.

**Retired figure.** F23 (Codex) is no longer referenced. The file is still present and untracked in `static/img/post-singularity/`; delete it if it is not wanted.

**Captions.** Captions of experimental figures were checked against `results/*.json` and the SVG labels.

**References.** There are 54 references, every one cited.

**New sources (verified in this commission or PS-04):**

- Amdahl 1967; Brown et al. 2024; Kim et al. 2025; Omohundro 2008;
- Wolpert and Macready 1997; Lehman and Stanley 2011; Lake et al. 2017;
- Arjovsky et al. 2019; Schölkopf et al. 2021; Kirkpatrick et al. 2017;
- V-JEPA 2 (62 hours of robot data; two labs);
- AlphaEvolve (0.7%; 48 multiplications), cited to arXiv 2506.13131.

## 8. Independent reader reviews

These were AI reviewers, not human peer review. Each was a fresh agent that saw only the article, never a prior score or a list of changes.

| Review | Score | Main findings, all acted on |
|---|---|---|
| R1 (first draft) | 58 | Title/body mismatch; Part III bolted on; symbol clashes (A, S, η, β, P, C/c); unexplained δ* parameters; 0.941 vs 0.922; overclaims ("mistaken accusations", "direction is robust", "only orderings meaningful"); unused π and ε; Katzke year; reproducibility overclaims |
| R2 (second draft) | 58 | \(c\) as lump vs flow; λ vs d; undefined \(L_i\) and x; Drexler/Vinge/Davidson/METR framing; Figure 5 both "conceptual" and failing; caption-label claim false; Exx tags in prose; Figure 14's fourth variant unreported |
| R3 (third draft) | 84 | All numbers recomputed and correct; tournament metric mislabelled; §13 hinge non sequitur; "original runs" / "consolidated" debris; Figure 8 vs 9 parameters; \(u\) units; relative gap undefined |

After R3, all eight must-fix items were fixed except one: R3's item 2, "set draft = false", is deliberately not done, because publication needs the author's approval. R3's optional items that were applied:

- the softened Fernández Domingos and Han inference;
- the frequent-rounds clause;
- the threshold bridge paragraph;
- dropping the "sixteen times" figure.

## 9. Final publication assessment (10 dimensions, 100 points each)

The previous 925/1,000 is not accepted. This is my own assessment, informed by R3; it is not independent.

| Dimension | Score | Reason |
|---|---|---|
| Intellectual direction | 92 | Clear, original thesis; a question rather than a conclusion |
| Conceptual foundation | 88 | Definitions, five-question device, three senses of singularity; generality has no quantitative measure, by design |
| Technical substance and accuracy | 90 | Maths recomputed by R3; one mislabel found and fixed; E07 is unreproduced on other machines |
| Use of evidence and citations | 87 | Primary sources, hedged; some late-2026 sources were checked only at abstract or page level |
| Authorial voice | 80 | Parts I, II and IV strong; Part III still partly a results register |
| Narrative coherence | 78 | The Part III links are now argued, but Part III remains a second essay by proportion |
| Readability | 74 | Long: about 13,300 body words |
| Mathematical presentation | 88 | All LaTeX, mobile-safe, symbols disjoint |
| Research integrity | 90 | Hypothesis and evidence separated; ledger maintained; no results changed; notebook status honest |
| Publication readiness | 70 | Blocked by notebook verification and title approval |
| **Total** | **837 / 1,000** | Below the 950 target. The remaining gap is structural (length and Part III proportion) and external (notebook), not editorial debris. |

## 10. Hugo build results

**Cloud minimal site** (Hugo 0.165.0 extended, `--buildDrafts`), using headless Chrome with local MathJax:

- 107 math nodes rendered, 0 MathJax errors, no raw LaTeX visible;
- all 15 figures load;
- 0 dangling in-page anchors;
- page width equals the viewport at 390 px (mobile) and 1366 px (desktop).

**Full site on the author's machine** (Hugo 0.165.0 extended plus Go 1.23.4 in /tmp, module hugo-bookkit v0.6.1, source copied to /tmp so nothing was written to the repo):

- 8,973 EN and 1,733 ZH pages built in 37 s with no warnings;
- every internal link from the article resolves: /books/digital-life/, /books/digital-life/04-now-there-are-two/, /books/the-thinking-machine/, /books/machine-coding/, /post/singularity/;
- static/ (515 MB) was not copied, so static assets were not exercised in that build.

## 11. Outstanding blockers before publication

1. **Notebook (POST-NB-03).** E07 must finish and reconcile on a fresh machine; E02/E04 digest tolerances must be reconciled; the notebook must be pushed. Then add the GitHub and Colab links to Reproducibility and remove the "does not yet finish" sentence.
2. **Author approval:**
   - title;
   - the AI_PROPOSED items in the position ledger, especially "cargo-cult intelligence", the being/instrument distinction, the §13 threshold argument and the §9 computational analogues;
   - the first-person statements of experience in §5;
   - whether to split Part III.
3. **Front matter.** Switch `draft = false` only on approval. The thumbnail `F01.png` exists in `static/img/post-singularity/`.
4. **Uncommitted work in the repo.**
   - From this commission and PS-04: the article, F18, F19 and F21, `research/post-singularity/post-singularity-0{4,5}/`, and the updated research scripts and publication files.
   - Unrelated changes, not touched by this commission: `irelands-triple-lock.md`, `layouts/_default/single.html`, `scripts/apply_edits.py` and the notebook-inventory work.
