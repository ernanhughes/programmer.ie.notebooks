# Focused new literature review (POST-SINGULARITY-04)

Verified 2026-12-02 via websearch; primary sources preferred. Existing [1]–[31] audit not repeated.

- LeCun (2022) Path Towards Autonomous Machine Intelligence v0.9.2 — modular AMI (configurator, perception, world model, cost, actor, memory), hierarchical JEPA in representation space, energy-based, self-supervised; proposal not result; configurator decomposition unresolved. [36]
- I-JEPA (Assran et al. 2023, arXiv:2301.08243) — image latent masked prediction. V-JEPA (Bardes et al. 2024, arXiv:2402.17142) — video latent masked prediction, ~2M videos. V-JEPA 2 (Assran et al. 2025, arXiv:2506.09985) — >1M hrs video +1M images, ViT-g ~1B, action-conditioned planning head, SOTA motion/anticipation/VQA when aligned. Code/checkpoints released; V-JEPA 2.1 (Mar 2026) targets motion/detail balance. [37][38]
- Chollet (2019) On the Measure of Intelligence, arXiv:1911.01547 — skill-acquisition efficiency, ARC novel-task benchmark, stood unbeaten for years while others saturated. [32]
- Legg & Hutter (2007) Universal Intelligence, Minds & Machines 17(4) — goal achievement across environments, from 71-definition survey via AIXI lineage. [33]
- Finn et al. (2017) MAML, ICML, arXiv:1703.03400 — gradient-based meta-initialisation for few-step adaptation; needs task diversity else ≈ transfer. [39]
- Ellis et al. (2021) DreamCoder, PLDI — wake-sleep library learning, E-graph refactoring, 8 domains (planning, graphics, physics laws incl. dot/inverse-square), joint library+search bootstrap. [40]
- Wang et al. (2019) POET, arXiv:1901.01753 — paired environment/agent co-evolution, ES optimiser, stepping-stone transfers; novelty within designed space. [41]
- DeepSeek-AI (2024) V3, arXiv:2412.19437, 26–27 Dec 2024 — 671B MoE/37B active, 14.8T tokens, MLA/DeepSeekMoE aux-free/MTP/FP8, 2.788M H800 hrs ($5.576M @ $2/hr) for reported stages only; excludes research/ablations/salaries/hardware. [34]
- Novikov et al./DeepMind (2025) AlphaEvolve — Gemini Flash/Pro + evolutionary loop, matrix/math/infra results; internal at launch, no independent validation. [35]
- Hutter (2005) Universal AI, Springer — AIXI optimal Bayesian RL, Solomonoff + expectimax; incomputable, needs priors/utility/compute. [42]
- Schmidhuber (2007, first 2003) Gödel Machine — provably optimal self-rewriter given provability; more flexible than AIXI(t,l) on utility/enumerability; proof search is the bottleneck. [43]
- Amdahl (1967) — serial fraction bounds parallel speedup; used only for parallelisation limits analogy.
- Wolpert & Macready (1997) NFL — averaged over all problems no optimiser dominates; does not imply practical generalisation impossible (real distributions structured). Cited to prevent misuse, not as impossibility proof.

Synthesis: measurement (ARC/universal) defines target; meta/library/open-ended/causal/continual supply candidate transition mechanisms; universal agents supply formal upper bounds not implementations. No source demonstrates E→G necessity. Table in §14 records what improves / supplied externally / transfer evidence / limits per approach.
