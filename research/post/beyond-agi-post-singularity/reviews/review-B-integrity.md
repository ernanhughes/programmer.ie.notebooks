# Review B: research integrity and citations (POST-SINGULARITY-01)

## Verdict

**Major revision.** Every cited source I checked exists with correct metadata, and I found no fabricated references. The ledger is unusually honest about unread equations, exclusions and corrections. The problems are elsewhere:
- one citation that inverts what its source found (Root);
- one behavioural citation that overstates its evidential status;
- an E13 empirical analysis whose headline numbers and uncertainty interval are not fit to publish as they stand;
- a novelty claim that misses the closest economics precedents;
- several conclusion-level generalisations that go beyond the illustrative experiments.

## Findings

### Critical
None. No fabricated or unresolvable citations were found.

### Major

**M1. Root (2026) [11] is misattributed (§7).** The text says an indefinitely repeated PD "can sustain cooperation by trigger strategies… RAND itself notes this… so does later RAND work [11]". Root's abstract says the opposite: repeated-game dynamics, wonder weapons and preemption are extensions "each of which" intensifies competition. Only accumulated catastrophic risk opens room for cooperation. A secondary summary of the full text describes a *finite* n-stage game in which cumulative payoffs raise the chance of winning, so advantage accumulates rather than erodes.
- Evidence: https://www.rand.org/pubs/perspectives/PEA4788-1.html ; https://fddi.fudan.edu.cn/_t2515/1f/e4/c21253a794596/page.htm
- Fix: cite Root as *opposing* work in §9. Its result (finite horizon plus cumulative advantage means repetition worsens racing) is exactly the low-λ/high-γ, finite-horizon regime, and the article should say how its framework maps onto it. The ledger lists Root only as V-abs, so read the full text first.

**M2. The Fernández Domingos & Han [12] framing overstates the evidence (§7).** "In a pre-registered experiment… found that unsafe choices tracked competitive position" implies a confirmed pre-registered result. The arXiv abstract says the *pre-registered* comparison (risk levels) was **not supported**. The ahead/behind effect comes from *exploratory* analysis.
- Evidence: https://arxiv.org/abs/2607.26034
- Fix: say "exploratory analyses of a pre-registered experiment (whose pre-registered hypothesis was not supported)…".

**M3. The E13 headline numbers are not publishable as stated (§10, Fig. 11).**
- (a) `data/sources.json` says the extract must be re-run on the official CSV "before publication of any E13 number as final". The article still headlines 7.1 months (3.7–8.2) to one decimal place. I confirmed that epoch.ai is blocked here too (proxy 403), so I could not check the file.
- (b) The article does not disclose that the values were transcribed through a *web-fetch summarisation tool*, which can corrupt or invent figures. Two anchor values do check out: Claude 3.5 Sonnet = 130.0 and GPT-5 (medium) = 150.0, which match the ECI scale. Completeness is unknown: 132 rows, and **no open-weight model after 2025-07-12**. There are undocumented duplicate rows (o3, o3-mini, o1-mini, Claude Opus 4.1, Qwen2.5-72B, Llama 3.1-405B, etc.) with differing scores.
- (c) The bootstrap is invalid as reported. The point estimate (7.08) sits near the top of its own 95% interval, and the bootstrap mean is 6.17 (`results/e13/frontier_lag.json`). Resampling models with replacement drops about 37% of frontier models per draw, so the interval estimates a systematically lower frontier. A naive bootstrap of a running maximum is known to be inconsistent.
- (d) "The spread itself is a finding" is unsupported. Epoch's ~3 months / ~7 ECI points covers a different window and the full dataset. The extract gives a *smaller* vertical gap (5.5 points) but a time lag more than twice as long, so window, slope and completeness effects are confounded. None of this is a measurement-method finding.
- Fix: demote E13 to "illustrative re-analysis pending official data". Report the median and range only. Drop or replace the bootstrap (for example, a block bootstrap over time, or no interval at all). Disclose the transcription method and the duplicates in the article. Delete the "spread is a finding" sentence.

**M4. The originality claim ignores the closest precedents (§7, §9).** The stated novelty is "the link between the cooperation threshold and the rates of diffusion and compounding". Technically this means substituting the present value of an exponentially decaying stream, v0/(λ+r−γ), into RAND's prize gap and into the textbook δ* = (T−R)/(T−P). That is a one-line substitution. Leader advantage eroded by imitation is the core of step-by-step innovation models: Aghion, Harris, Howitt & Vickers (2001, *RES* 68(3)). The patent-race literature covers similar ground. Biais, Landier & Vives [19] already have country-level lag costs and lead benefits, including distillation. Han et al.'s "To regulate or not" (in the ledger as #17 but **not cited**) shows that race time-scale decides whether regulation is needed. For §7's monitoring results, punishment phases of limited length under imperfect monitoring, triggered by false alarms, are Green & Porter (1984, *Econometrica* 52(1)). None of these is cited.
- Fix: cite them. Restate the contribution as "applying known imitation-lag and imperfect-monitoring results to RAND's AGI-race structure, with explicit time-unit and double-counting checks". That is real but modest. Remove "This is the paper's main analytical result" or justify it.

**M5. Conclusions are generalised beyond illustrative experiments (§14, §15).**
- "In every scenario modelled, institutional responsiveness changed outcomes more than the shape of the technology curve" is not supported. Only E12 (illustrative, unmeasured indices) compares institutional speeds, and no experiment puts that comparison against the shape of the technology curve on a common metric.
- "The largest welfare effects come from how fast institutions adapt" is likewise unsupported: E12 computes no welfare.
- Fix: limit both to E12's ordering, or delete them.

### Minor

- **m1.** In §13, "METR's flat capability index" is wrong. METR reports no strong *acceleration or deceleration*; the index is rising. §3 gets this right. Evidence: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- **m2.** For Jones & Tonetti [6], "calibrating to a century of automation" is inaccurate: the data run from 1950 to 2023.
- **m3.** §9 says "every source checked against its publisher". The ledger shows 16 of 30 sources verified at abstract level only (V-abs), including Root, Althoff, Davidson and Baker. Say this in the article.
- **m4.** For Baker et al. [13], add the abstract's caveat that "many of these technologies have yet to be built or stress-tested". Harack et al. [14] also qualify that some agreements need substantial infrastructure.
- **m5.** For Davidson et al. [5], the article omits their headline result: a singularity within six years under full software automation, with bottlenecks not overturning this if automation is fast. This bears directly on Fig. 3's claim that constraints remove divergence, and balance requires it.
- **m6.** In the front-matter description, "tested with fourteen reproducible experiments" implies empirical testing. Thirteen of the fourteen are identities, propositions, simulations or illustrations. Use "explored".
- **m7.** For Srikanth et al. [7], "improved its own code through seven successive rounds on held-out benchmarks" conflates two things. The seven improvements were found on selection tasks during one 8-day run; the gains were then *evaluated* on held-out benchmarks. One system, one run, preprint.
- **m8.** §9 says "The framework here explains where in parameter space each of these readings applies". Biais et al. already partition PD, coordination and chicken by parameters. Change "explains" to "offers one parameterisation of".
- **m9.** Evidence-type labelling is good: every caption is marked Illustrative, Conceptual or Empirical-provisional, and the manifest tags each result. Only E13's prose prominence is out of line.

## Citations verified (web, 2 Dec 2026)

18 checked. Accurate: [1] RAND RR-A4245-1 (PD condition, "coordination game", grim trigger, folk theorem, p-continuation all present; https://www.rand.org/content/dam/rand/pubs/research_reports/RRA4200/RRA4245-1/RAND_RRA4245-1.pdf), [9] Althoff ("not currently strong enough… appear to be strengthening"), [14] Harack, [17] Katzke & Futerman, [18] Martin & Kelly, [19] Biais et al., [20] Frelinger & Mueller (exact phrase confirmed), [23] Ho et al., [24] Epoch 2025 (~3 mo, ~7 ECI pts), [25] Epoch 2026 (~4 mo, ~8 pts), [28] Brands. Accurate with issues: [5] (m5), [6] (m2), [7] (m7), [8] (m1), [13] (m4). **Misattributed:** [11] (M1). **Overstated:** [12] (M2). Not web-checked: [2–4], [10], [15], [16], [21], [22], [26], [27]. These are long-established works, and the ledger's metadata for them is plausible.

## Scores

- **Research integrity and citation quality: 108 / 150.** The reference list is clean, and the ledger, provenance and evidence-type tags are exemplary. Points are lost for one inverted attribution (M1), one overstated status (M2), the E13 publication of numbers the project's own provenance file says are not final, with an invalid interval (M3), and several small inaccuracies (m1–m4, m7).
- **Treatment of opposing evidence: 34 / 50.** Brands, discontinuous takeoff, misuse risk, METR and Althoff are stated fairly, and §13 gives real falsifiers. But it recasts the most directly opposing formal result (Root: repetition plus cumulative advantage worsens racing) as support. It omits Davidson's bottleneck-robustness result and leaves Han et al. uncited.
- **Original intellectual contribution: 55 / 100.** The real contributions are the synthesis, the PD-ordering identity, the time-unit and double-counting audit, the concentration decomposition and the B1-vs-B2 discriminating prediction. The core result, however, plugs a standard decaying-stream present value into a standard trigger threshold. The monitoring results restate Green–Porter. The article claims novelty without citing the imitation-lag (Aghion–Harris–Howitt–Vickers) or imperfect-monitoring precedents. A properly limited claim would be credible, but the present one is overstated.
