+++
title = "Beyond AGI: Technological Competition in a Post-Singularity World"
date = '2026-12-02T10:00:00Z'
draft = true
description = "Do we know how to amplify intelligence without knowing how to make it general? Effective versus general intelligence, recursive improvement, and the strategic consequences when advantages diffuse and compound."
tags = ["AI", "AGI", "Singularity", "Game Theory", "AI Governance", "Research"]
categories = ["Research"]
author = "Ernan Hughes"
thumbnail = '/img/post-singularity/F01.png'
+++

*Effective intelligence, general intelligence, and the strategic consequences when advantages diffuse and compound*

**Research identifier:** POST-SINGULARITY-01, revised under POST-SINGULARITY-04 · **Type:** theoretical and computational research with a critical literature review · **Code and notebooks:** see [Reproducibility](#reproducibility)

## Part I — What are we actually building?

## 1. The race without a finish line

A machine does not need muscles, a human body, or a biological understanding of physical effort to move vastly more earth than a human. An excavator changed the relationship between physical strength and what a person could build. The strength of the operator ceased to determine how much earth could be moved.

Artificial intelligence may be bringing about a comparable change in intellectual work. A system does not necessarily need to reproduce human cognition to perform intellectually valuable work at extraordinary speed and scale. A calculator does not understand mathematics as a mathematician does, yet it transformed the value of manual calculation. The productive question is not whether the machine thinks like us. It is what becomes possible when the intelligence available to a person is no longer limited to the intelligence of that person.

That is the central thesis of *The Thinking Machine*: humans can extend their effective intellectual capabilities through artificial intelligence. The machine becomes part of the process through which thoughts develop — read an answer, notice something new, ask another question, and after a while you are exploring a question you could not have formulated when you began.

If we make intelligence a thousand times faster and apply a thousand instances of it, have we made intelligence a million times greater? This article argues that the question has no simple answer, and that the missing answer matters. We know how to amplify intelligence. We are beginning to understand how to apply intelligence to its own improvement. But we have not established the mechanism that necessarily turns increasingly effective intelligence into increasingly general intelligence.

That missing mechanism is the subject of this article, and the foundation of a proposed next book, *Digital Intelligence: From First Principles*.

Only after establishing that intellectual problem will this article introduce the RAND framework for technological competition. The original article began by assuming that AGI might not be a destination and that the singularity might already be under way. The revised article asks why AGI might not be a destination along our current trajectory, what a genuinely different trajectory would look like, and what follows strategically while we remain on the first.

## 2. What is intelligence?

Begin with a practical definition: intelligence is a capacity to acquire, interpret and apply information to understand situations, solve problems and achieve objectives.

Distinguish intelligence from the amount of computational activity taking place. A system can perform vast amounts of computation without displaying much intelligence. Do not equate intelligence with consciousness. A system can solve problems and achieve objectives without possessing subjective experience, and the article's argument does not depend on settling that philosophical question.

The author's position, preserved throughout, is that artificial systems can exhibit behaviour functionally comparable to human intelligence while their underlying mechanisms need not be equivalent to human cognition. Human cognition should be treated as evidence and inspiration, not necessarily as a specification. That distinction runs through *Digital Life* and returns in Sections 10–12.

## 3. Effective intelligence and general intelligence

These operational definitions organise the investigation. They are proposed meanings for this article, not claims about universally accepted terminology.

**Effective intelligence** is the capacity of a system to produce useful intellectual outcomes under specified conditions. The system may include a model, multiple models, algorithms, humans, tools, external memory, search, verification and computational infrastructure. It is measured through outcomes — correctness, reliability, difficulty of tasks solved, time, cost, resource consumption, supervision required, rework, and novelty where relevant — not through assumptions about the nature of the underlying intelligence. Do not reduce every dimension to a single intelligence score.

**General intelligence** is the capacity to acquire, adapt and transfer useful capabilities across unfamiliar problems and environments. It is not the number of tasks a system already knows how to perform. It concerns how the system responds when its existing capabilities are insufficient: acquisition of unfamiliar skills, discovery of useful representations, adaptation to changed rules, transfer of previously discovered knowledge, efficient learning from limited experience, recognition of the limits of existing methods, and selection of appropriate new methods.

Effective and general intelligence are not mutually exclusive. Existing language models already exhibit substantial generalisation. The research question is whether increasing effective performance necessarily increases the relevant form of generality. The hypothesis investigated here is that it need not — that amplifying effective intelligence and developing general intelligence may require different mechanisms.

This relates to two established literatures. François Chollet defines intelligence as skill-acquisition efficiency — how quickly a system can learn new tasks — and operationalises it through the Abstraction and Reasoning Corpus (ARC), tasks deliberately outside every training distribution <a id="cite-32"></a>[[32]](#ref-32). Shane Legg and Marcus Hutter define universal intelligence as an agent's ability to achieve goals across a wide range of environments <a id="cite-33"></a>[[33]](#ref-33). Both point at generality rather than accumulated task skill. Benchmarks that reward memorised competence can saturate while leaving the generality question untouched, and any fixed test can be gamed once systems train on everything. The article uses these definitions as lenses, not as settled measures.

## 4. The amplification problem

Suppose an artificial system operates at approximately human-level competence on a particular intellectual activity, and suppose it can perform that activity 1,000 times faster than a human, across 1,000 concurrent instances. Does this create intelligence one million times greater than human intelligence? Do not accept that conclusion without qualification.

Introduce an illustrative accounting model:

```
A = C × S × N × η
```

Where A is effective intellectual throughput, C is useful output per baseline operation, S is a processing-speed multiplier, N is the degree of parallel execution, and η is effective coordination and conversion efficiency. This is an accounting identity for discussion, not an established law of intelligence.

Multiplying intellectual activity is not multiplying intelligence. Distinguish computational throughput, intellectual throughput, quality of outcomes, difficulty of solvable problems, generality, and efficiency. Parallelisation faces independent versus dependent tasks, communication costs, duplication, correlated errors, serial bottlenecks, verification load, resource consumption, supervision, and negative value from incorrect output. Where useful, Amdahl's law describes the serial limit: the speedup of a task with a serial fraction is bounded even as parallel resources grow without limit.

Even so, small conversion efficiencies matter. Under the stated assumptions, even 1% effective conversion of a theoretical millionfold throughput increase is a 10,000-fold throughput increase. That is an extraordinary economic fact. It does not establish a corresponding increase in general intelligence. A system can be extraordinarily effective within its operating envelope while remaining unable to acquire unfamiliar capabilities outside it. Simple examples make the point: a thousand fast calculators do not become a mathematician; a thousand parallel searchers with the same blind spot share the same blind spot.

## 5. When quantity becomes quality

Additional computation can improve outcome quality when an algorithm transforms quantity into selection. For independent attempts with success probability p:

```
P(success after n attempts) = 1 − (1−p)^n
```

The assumptions matter: a nonzero probability of success, independent or appropriately modelled attempts, reliable selection or verification, and sufficient resources. Correlated errors break the formula — when every attempt shares the same misunderstanding, n attempts reproduce the same failure. And no number of attempts solves a problem the search process is incapable of expressing.

Distinguish independent parallel attempts, search and selection, collaborative exploration, adaptive search, reusable abstraction discovery, and recursive improvement. The insight is algorithmic: what converts activity into outcomes is the mechanism for generating candidates, evaluating them, retaining what works, and searching differently next time. Those mechanisms are investigated in Section 14. No new large experiments are added here; the point is made through analytical examples and cited research.

## 6. Strong models, better algorithms and nonlinear innovation

Preserve the author's practical experience: an insufficiently capable model can produce negative net value — directing work toward incorrect conclusions, generating plausible but invalid research, introducing implementation defects, increasing verification load, producing expensive rework, and misleading the operator into abandoning a promising approach. Above a task-specific minimum useful capability threshold, a model can contribute positively; below it, automation can increase total cost. This is a hypothesis about particular workflows, not a universal model threshold.

Distinguish three mechanisms of progress: model improvement (representations, reasoning, reliability), algorithmic improvement (architectures, training, inference, search, learning, memory, verification), and system improvement (the processes through which capabilities are organised and applied, as in *Machine Coding*: models, repositories, planning, implementation, testing, review, correction, repeated execution). Coding illustrates how complete system capability can increase without a corresponding increase in every underlying model capability — and without solving unrestricted autonomous software engineering.

The author expects stronger models to keep improving ordinary intellectual work, but the most dramatic changes may come from algorithmic or system innovation. Present this as a forward-looking hypothesis.

Technological impact is not proportional to development investment. A discovery can change the relationship between compute, cost, time and access. DeepSeek-V3 is a bounded historical example. The technical report describes a 671-billion-parameter Mixture-of-Experiments model (37 billion active per token), trained on 14.8 trillion tokens, with 2.788 million H800 GPU-hours for the reported stages — about $5.576 million at an assumed $2 per GPU-hour <a id="cite-34"></a>[[34]](#ref-34). The report explicitly excludes prior research, ablations, salaries and hardware amortisation. Do not claim the model was developed for the training-run cost. The relevant architectural facts are Multi-head Latent Attention, DeepSeekMoE with auxiliary-loss-free balancing, FP8 mixed precision, and multi-token prediction. The point is that integration of known efficiencies changed what was achievable at a given compute budget — not that compute is irrelevant. Ho et al.'s estimate that compute for fixed language-model performance halved roughly every eight months, with compute scaling still contributing more than algorithms, is the opposing evidence to preserve <a id="cite-26"></a>[[26]](#ref-26).

Algorithmic search using existing models can also produce discoveries. AlphaEvolve combines large language models with evolutionary search to generate, test and optimise algorithms, reporting improvements in mathematical constructions and production infrastructure <a id="cite-35"></a>[[35]](#ref-35). At launch it was an internal system without independent external validation — report the mechanism and the limitation together.

Connect this to competitive moats: compute, capital, proprietary models, data, engineering knowledge, distribution, relationships and algorithms. Algorithmic innovation can alter the value of advantages without reproducing a leader's infrastructure. Gradual diffusion and discontinuous discovery differ. Larger laboratories can also produce algorithmic innovations, and greater resources may raise the probability of discovery; do not assume breakthroughs favour small organisations.

## 7. Two technological trajectories

This is the central intellectual contribution.

**Trajectory A — Effective intelligence amplification.** A system becomes more capable through stronger models, greater throughput, parallelism, tools, feedback, orchestration, verification and recursive process improvement. It may produce extraordinary outcomes, accelerating development, even a singularity in the productive sense of Section 16. It does not necessarily increase general intelligence.

**Trajectory B — General intelligence development.** A system becomes more capable of acquiring unfamiliar capabilities, discovering representations, learning unfamiliar rules, developing reusable abstractions, transferring knowledge, recognising invalid assumptions, changing its own learning mechanisms, and discovering how intelligence should be applied.

The question is: **what mechanism would turn increasingly effective intelligence into increasingly general intelligence?** Do not assume the trajectories are independent — model training, inference computation, tools and search may already improve some generality — but there is no established necessary relationship under which improving E must eventually create AGI.

Use simplified conceptual coordinates `E(t)` for effective intelligence and `G(t)` for generalisation capability. Increasing E does not logically guarantee an increase in G. Do not present these as measurable scalar properties.

![Effective intelligence versus generality](/img/post-singularity/F18.svg)

*Figure 8. Effective intelligence and generality can develop along different trajectories. Hypothetical, not measured.*

## 8. Recursive improvement: what is being improved?

Distinguish two loops.

Effective recursion: perform a task, evaluate the outcome, improve the process, perform future tasks more effectively. Generalisation recursion: encounter an unfamiliar environment, discover relationships, develop abstractions, test and transfer them, improve the learning process, encounter another unfamiliar environment. These are different research targets. Neither loop guarantees cumulative improvement — retained improvements, causal validation, generalisation tests and total resource accounting decide.

Distinguish improvement per research cycle, frequency of cycles, improvement per unit time, improvement of a particular task, and improvement of learning across unfamiliar tasks. Constant proportional gains per cycle can compound exponentially per cycle; an increasing rate of successful cycles could accelerate further; diminishing returns, evaluation difficulty and physical constraints can prevent sustained acceleration. Preserve the existing power-law models (`dK/dt = κK^(1+φ)`) and their limitations. Do not treat simulations as proof that either loop is operating explosively in reality.

![Two recursive improvement loops](/img/post-singularity/F21.svg)

*Figure 9. Recursive effective-performance improvement versus recursive improvement in acquiring unfamiliar capabilities. Conceptual.*

## 9. Would a generally intelligent system improve itself?

Challenge the implicit sequence: intelligence → AGI → autonomous self-improvement → superintelligence → singularity. Ask which mechanism justifies each transition. Why would a generally capable system attempt to improve itself? What objective would it pursue, where would that objective originate, would it have access to the mechanisms, could it evaluate proposed improvements, would intelligence bring autonomy or independent motivation? These are separately engineered properties.

Persistent externally specified objectives can produce goal-directed behaviour, and instrumental reasons for self-improvement may arise under particular objective structures. The author's concern is that general capability alone does not supply objectives or mechanisms. A machine could be extraordinarily capable while remaining an instrument through which other objectives are pursued.

Introduce the distinction between **a superintelligent being and a superintelligent instrument**. Connect the latter to *The Thinking Machine*: intelligence as a resource through which humans think and act beyond their unaided capabilities.

## Part II — Beyond human intelligence

## 10. Human cognition is evidence, not specification

*Digital Life* does not assume digital life must reproduce biological organisation. Organisms are shaped by substrate constraints; computational systems have different possibilities. Birds demonstrate flight is possible; they are not the engineering specification for aircraft. Apply the same reasoning: **human intelligence demonstrates intelligence is possible; it does not provide the engineering specification for AGI.** Preserve the book's experimental philosophy: names are not evidence, resemblance is not mechanism, observations and interpretations differ, biological categories must earn applicability, controls must eliminate alternatives, explanations can fail while phenomena survive, and small substrates can serve as experimental microscopes. Do not claim *Digital Life* demonstrated intelligence. Use its methodology and substrate insights.

## 11. Digital intelligence inhabits a different substrate

Human cognition emerged under a body, limited lifespan, restricted communication, limited working memory, particular senses, biological needs, hazards, social relationships and selection. Computational intelligence operates under distributed execution, checkpointing, state restoration, branching, merging, external memory, replaceable components, concurrent execution, arbitrary observability, and its own scarcities — computation, bandwidth, time, information, communication latency. Computation is not free from physics; hardware remains bound by energy, time, material and communication limits. But functional organisation need not resemble an organism.

Consider hypothetical analogues (not demonstrated properties): distance as causal separation, identity as continuity of computational organisation, memory as earlier state causally affecting later behaviour, reproduction as branching, scarcity as computation/bandwidth/time/information, death as irrecoverable loss of relevant organisation, importance as consequences under constraints. A detector requiring a compact connected body could miss distributed causal reproduction; a benchmark built only around familiar human problems could miss other adaptive organisation — while unfamiliar behaviour is not automatically intelligent. Evidence remains necessary.

## 12. The danger of cargo-cult intelligence

Human cognition supplies inspiration — memory, attention, planning, perception, world models, prediction, motivation, learning. Implementing components with these names does not establish the property. **Names are not evidence. Resemblance is not mechanism.** Two mistakes: assuming a resemblance establishes the property, and assuming reproducing human components is necessary for digital generality. Aircraft required discovering flight mechanisms, not copying birds. Do not claim biologically inspired research is misguided; human cognition remains a valuable source of hypotheses. The objection is to treating resemblance as evidence or inspiration as specification.

## 13. JEPA and the search for generalisation

Investigate Yann LeCun's Joint Embedding Predictive Architecture from primary sources. The position paper *A Path Towards Autonomous Machine Intelligence* (v0.9.2, June 2022) proposes modular cognitive architecture — configurator, perception, world model, cost, actor, memory — with hierarchical JEPA trained self-supervised in representation space rather than reconstructing every pixel <a id="cite-36"></a>[[36]](#ref-36). I-JEPA learns predictive image representations (Assran et al., 2023) <a id="cite-37"></a>[[37]](#ref-37); V-JEPA learns video representations by masked latent prediction (Bardes et al., 2024), scaled in V-JEPA 2 to over a million hours of video plus images with an action-conditioned planning head (Assran et al., 2025) <a id="cite-38"></a>[[38]](#ref-38). These are valuable capabilities.

The author's scepticism is architectural, not dismissive: does reproducing human- and animal-inspired prediction necessarily provide a path to AGI? Address: what generality JEPA improves, what the designer supplies (objectives, costs, action spaces), what is learned versus configured, whether it adapts across structurally unfamiliar environments, whether it discovers its representational requirements, what remains externally supplied, whether better prediction yields more general learning, and whether JEPA could serve inside a different generalisation architecture. Preserve the scepticism while representing the strongest technical case.

Ask what world a digital intelligence should model. A system might benefit more from discovering relationships involving programs, complexity, information dependencies, representational transformations, available resources, learning mechanisms and causal structure than from modelling only the familiar physical environment. This is a proposed emphasis, not a claim that JEPA excludes computational domains.

## 14. What mechanisms might make intelligence general?

A focused review of candidate transition mechanisms — not an indiscriminate survey. All new claims carry verified references; the existing [1]–[31] are preserved.

**Measuring generality.** Chollet's skill-acquisition efficiency and ARC [[32]](#ref-32); Legg and Hutter's goal-achievement across environments [[33]](#ref-33); sample efficiency and held-out skill acquisition. Fixed benchmarks can be gamed; generality is about the reframing power, not just the score.

**Meta-learning.** Model-agnostic meta-learning optimises initial parameters for fast adaptation via few gradient steps (Finn, Abbeel & Levine, 2017) <a id="cite-39"></a>[[39]](#ref-39); learned optimisers; meta-reinforcement learning. Distinguish genuine transfer from memorisation of a fixed task distribution; task diversity decides whether meta-learning beats transfer.

**Program induction.** DreamCoder jointly learns a library of reusable components and a neural search policy through wake-sleep library learning, showing that discovered abstractions (map, fold, vector algebra, inverse-square forms) accelerate later synthesis across eight domains (Ellis et al., 2021) <a id="cite-40"></a>[[40]](#ref-40). The lesson is reusable abstraction versus accumulated examples.

**Open-ended learning.** POET pairs environment generation with agent optimisation, preserving stepping-stone transfers (Wang et al., 2019) <a id="cite-41"></a>[[41]](#ref-41); novelty search, quality-diversity, MAP-Elites, automatic curricula. Distinguish human-designed search spaces from genuinely discovered properties.

**Causal learning.** Causal discovery, active learning, experimental design, counterfactuals, invariant representations — relationships that survive when superficial properties change.

**Continual learning.** Memory, transfer, catastrophic-forgetting controls, persistent adaptive state. Retaining information is not retaining what measurably improves future learning.

**Foundations.** AIXI as optimal Bayesian reinforcement learning under Solomonoff induction (Hutter, 2005) <a id="cite-42"></a>[[42]](#ref-42); Gödel machines as provably optimal self-rewriters (Schmidhuber) <a id="cite-43"></a>[[43]](#ref-43); intrinsic motivation and curiosity. These are theoretical universal agents, not practical AGI. The No Free Lunch theorems constrain optimisation over all possible problems; they do not show practical generalisation is impossible, since real problem distributions are structured.

| Approach | What improves | What is externally supplied | Evidence of transfer | Limitations | Relevance |
|---|---|---|---|---|---|
| Skill-efficiency benchmarks (ARC) | Measurement of acquisition | Priors, task framing | Human-soluble novel tasks | Gameable once trained on | Defines target |
| Meta-learning (MAML) | Few-step adaptation | Task distribution, loss | Few-shot transfer | Memorisation without diversity | Initialisation for generality |
| Library learning (DreamCoder) | Reusable abstractions | Primitives, domains | Faster later synthesis | Bounded domains | Abstraction discovery |
| Open-ended (POET) | Diversity + solutions | Search space, selection | Stepping-stone reuse | Designed novelty | Environment co-evolution |
| Causal/active | Invariant relations | Interventions, controls | Out-of-distribution robustness | Experiment cost | Transferable structure |
| Continual/memory | Retention | Architecture, rehearsal | Reduced forgetting | Forgetting, interference | Persistent improvement |
| Universal agents | Formal optimality | Compute, priors, utility | Theory only | Incomputable | Upper bound, not implementation |

## Part III — The consequences

## 15. A singularity without AGI

Distinguish four meanings, explicitly reconciling the earlier informal use in *The Singularity Is Here* with the stronger mathematical definition used here.

**Productive singularity.** The scale and structure of cognitive work changes through machine amplification — humans, models, tools, context, tests, memory, verification, feedback. The author argues this transformation is already under way. It does not require machine consciousness or generality.

**Recursive technological transition.** AI contributes to improving the systems, algorithms and infrastructure through which AI is developed. Bounded mechanisms exist; strength and sustainability are empirical.

**Strong singularity.** Sustained acceleration beyond ordinary exponential growth under `dK/dt = κK^(1+φ)` with `φ>0`, formal divergence at `t* = K₀^(−φ)/(φκ)`. Preserve the power-law model and the network extension below. The stronger claim remains an identified hypothesis, not a demonstrated fact.

**AGI.** Broad capability acquisition and adaptation. Not a necessary intermediate step in the preceding transformations. We may already be experiencing extraordinary change without having created it.

![Alternative paths to the singularity](/img/post-singularity/F23.svg)

*Figure 10. The conventional AGI-centred narrative versus distributed effective-intelligence amplification. Conceptual; neither path is a measurement.*

## 16. Why a singularity does not require AGI

Economic growth theory reached this conclusion before the AI industry. Aghion, Jones and Jones showed singularities can arise without full automation, warning about essential hard-to-improve tasks <a id="cite-4"></a>[[4]](#ref-4). Davidson, Halperin, Houlden and Korinek derive explosive growth when technological and economic feedbacks outweigh diminishing returns; automating software research plus ~5% of other tasks yields a singularity within six years in their calibration, with bottlenecks not overturning it if automation advances fast enough <a id="cite-5"></a>[[5]](#ref-5). Jones and Tonetti, calibrating to US automation history, find acceleration that weak links tame <a id="cite-6"></a>[[6]](#ref-6).

Use the deliberately simple innovation network (Figure 2): algorithms, software, research productivity, evaluation, hardware, deployment, each with `Kᵢ`, `K̇ᵢ = bᵢRᵢ∏ⱼKⱼ^βⁱʲ − μᵢKᵢ`. This is the author's specification, not Davidson et al.'s model. Symmetric no-depreciation collapses to single-stock with `1+φ = Σβ`, diverging iff the sum exceeds one (with depreciation, output must also exceed depreciation at the start). For 400 random six-sector networks, threshold-crossing tracked spectral radius `ρ(β) > 1` except within 0.01 of the boundary, where finite simulation cannot distinguish fast growth from blow-up (E07). That is a numerical regularity for this specification, not a theorem. No node needs to be general; every sector has diminishing returns alone.

![A distributed innovation network](/img/post-singularity/F02.svg)

*Figure 2. Feedback runs between technological domains rather than through one agent. Arrow width is the cross-sector exponent (E07).*

The same mathematics shows fragility. Saturation, rising difficulty or capped feedback remove finite-time divergence; depreciation and delay, at modelled strengths, only postpone it (Figure 3); stronger depreciation would remove it too. Evidence is mixed: an eight-day agent run found seven successive self-improvements matching or beating a strong human-engineered agent on four held-out benchmarks <a id="cite-7"></a>[[7]](#ref-7); METR task horizons double roughly every 3.6 months yet its capability index shows no strong public-frontier acceleration <a id="cite-8"></a>[[8]](#ref-8); Althoff et al. find loops strengthening but not self-sustaining <a id="cite-9"></a>[[9]](#ref-9). Premise 2 in its strong form is a scenario. The author's wager — local recursive acceleration in code generation, evaluation and kernel optimisation, invisible in GDP the way early industrialisation was invisible in national accounts — does not need to win for the rest to matter.

![Resource-constrained innovation trajectories](/img/post-singularity/F13.svg)

*Figure 3. The same superexponential core (`φ=0.3`, formal divergence at 66.7 months) under different constraints. Depreciation and delay postpone divergence (to about 134 and 145 months); saturation, rising difficulty and capped feedback remove it (E10).*

## 17. Rethinking RAND's technological race

RAND models two countries choosing Baseline or Accelerated development. `A` is first-arrival value, `B` second-arrival value, `x` the probability a cautious country still arrives first against an accelerating rival, `c` a shared risk cost paid by **both** whenever **either** accelerates. With Baseline as cooperation:

$$R=\tfrac12(A+B),\quad T=(1-x)A+xB-c,\quad S=xA+(1-x)B-c,\quad P=\tfrac12(A+B)-c .$$

RAND's headline condition is a prisoner's dilemma when

$$(0.5-x)(A-B)>c .$$

Three identities hold exactly: `T−R = (0.5−x)(A−B)−c`, `R−P = c`, `P−S = (0.5−x)(A−B)`. With `c>0` the single condition delivers the full ordering `T>R>P>S`; when it fails but `(0.5−x)(A−B)>0` (usual, `A>B`, `x<0.5`) the game is a stag hunt; when `(0.5−x)(A−B)<0` restraint dominates outright. Checked on random draws including `A<B` with no mismatches (E01, 93 tests). The shortcut is not general: with larger mutual-acceleration risk the same inequality can describe chicken — extensions must classify from the full ordering.

Why this matters after Sections 2–9: RAND assumes a destination conferring a decisive prize. Trajectory A needs no destination — capability keeps improving, advantages diffuse, exclusive advantages may compound, algorithms alter economics, dimensions progress at different rates. The strategic question becomes persistence and compounding of advantage, not proximity to AGI.

## 18. From a terminal race to continuous competition

Without a terminal milestone, being first delivers an *exclusive advantage flow* `v(t)` eroded by diffusion `λ` and possibly reinforced by exclusive compounding `γ`: `dv/dt = (γ−λ)v`, `v(t)=v₀e^((γ−λ)t)`. With discount `r`, `F = ∫₀^∞ v₀e^(−(λ+r−γ)t)dt = v₀/(λ+r−γ)`, valid only for `γ<λ+r`. Substituting `F` for RAND's gap gives `(0.5−x)v₀/(λ+r−γ)>c`. Faster diffusion shrinks the incentive; exclusive compounding enlarges it. As `γ→λ+r` the infinite-horizon value diverges — meaning the linear model has left its domain; use finite horizon `F_H = v₀(e^(kH)−1)/k`, `k=γ−λ−r`, stable near `k=0`.

A worked example (E02, independently quadratures-checked): `v₀=100`/month, six-month half-life (`λ≈0.116`), `r=1%`/month, 36-month horizon. Pure diffusion halves every six months; modest compounding stretches net half-life to ~8 months; at 14%/month compounding beats diffusion and the lead doubles every ~28 months while infinite-horizon value is undefined. Mapping `(0.5−x)F>c` over half-lives and compounding gives a phase diagram (Figure 5): below the boundary a stag hunt where restraint is an equilibrium; above, unilateral acceleration pays. Location moves with unobserved `x,c,v₀`; shape does not.

![Pure diffusion versus recursive compounding](/img/post-singularity/F05.svg)

*Figure 4. Exclusive advantage under diffusion alone, modest compounding, compounding matching diffusion, and compounding outrunning it (E04).*

![Acceleration-incentive phase diagram](/img/post-singularity/F07.svg)

*Figure 5. Where unilateral acceleration pays, for `x=0.2`, `c=300`, `v₀=100` (E04). Illustrative location; shape is the result.*

Algorithmic disruption may also arrive discontinuously — a jump process rather than smooth `λ,γ`. A future extension could represent shocks as jumps. No fifteenth experiment is added here; describe this as a possible extension without introducing underived formal results.

## 19. Continuous competition, cooperation and verification

A finitely repeated PD with a known last round unravels; an indefinitely repeated one can sustain cooperation by trigger strategies when players are patient enough <a id="cite-10"></a>[[10]](#ref-10). RAND already analyses grim-trigger cooperation when each round may bring no AGI [[1]](#ref-1). Root's finite-horizon wonder-weapon model, where advantage accumulates and raises decisive-weapon probability, reaches the opposite conclusion — repeated play intensifies competition unless catastrophic risk is large enough <a id="cite-11"></a>[[11]](#ref-11). That is the finite-horizon accumulating-advantage regime, not the diffusing-advantage regime here. Imitation eroding rents is old (step-by-step innovation <a id="cite-12"></a>[[12]](#ref-12)); limited punishment under imperfect monitoring goes back to Green and Porter <a id="cite-13"></a>[[13]](#ref-13). The contribution is applying them to RAND's structure with the threshold in diffusion/compounding rates.

Under grim trigger restraint needs `δ ≥ δ* = (T−R)/(T−P) = q/(q+p)`. In the diffusion-adjusted game `q=(0.5−x)F−c`, `p=c`, so `δ* = 1 − c/((0.5−x)F) = 1 − c(λ+r−γ)/((0.5−x)v₀)`. The threshold falls linearly with diffusion and rises linearly with exclusive compounding. If compounding nears `λ+r` it approaches one; if diffusion makes `q≤0` restraint is already a stage equilibrium. Three accounting points: each round creates advantage `v₀` whatever players do (acceleration changes who gets it plus shared cost); per-round discount `δ=ρe^(−rτ)` with continuation probability `ρ` keeps time units consistent, assuming created streams keep paying after interaction ends; durable advantages are not double-counted because linear dynamics superpose — booking each stream to its round matches explicit stock integration to 1e-15 (E05, a check of the linearity argument, exact only under linearity; logistic compounding overstated value 1.2–4× in tested cases).

![The grim-trigger threshold](/img/post-singularity/F09.svg)

*Figure 6. The threshold `δ*` across half-lives and compounding, three-month rounds. Orange marks available discount 0.941; below it restraint is self-enforcing (E05).*

For six-month half-life `δ*` is 0.74 without compounding, 0.80 at 3%/month, 0.86 at 6%; twelve-month half-life gives 0.86/0.92/0.98; three-month gives 0.50/0.56/0.62. The comparative static is the result: the bar for restraint rises with effective persistence `1/(λ+r−γ)` relative to `c/v₀`.

Behavioural evidence is suggestive: Fernández Domingos and Han's uncertain-horizon experiment found unsafe choices tracking competitive position — being ahead reduced unsafe play, falling behind increased it — with the pre-registered risk hypothesis unsupported <a id="cite-14"></a>[[14]](#ref-14). Leads that do not compound, gaps that diffuse, soften that pressure.

Monitoring is where cooperation fails. With detection `π` and false-alarm `ε`, grim needs `δ ≥ q/((π−ε)p+q(1−ε))`, reducing to `q/(q+p)` when perfect. Base case (six-month half-life, 3% compounding) perfect-monitoring 0.80 rises to 0.84 with perfect detection but 5% false alarms; with 10% false alarms no discount factor below one works unless detection exceeds ~50% (E06). Grim is brittle: at 3% false alarms cooperation survives on average only 17% of 200 rounds (about 33 rounds) — a single false accusation ends it forever. A forgiving strategy punishing exactly as long as needed to deter (nine rounds here, from exact value recursion with false alarms included) keeps cooperation 79% of the time. A canonical-PD tournament at 5% implementation error tells the same story: ~56% mutual cooperation under grim, ~75% under tit-for-tat, ~90% under generous tit-for-tat or win-stay-lose-shift. Verification research moves usefully here — six largely independent AI-development verification layers <a id="cite-15"></a>[[15]](#ref-15), though unbuilt/unstressed, and an Oxford analysis that many agreements are verifiable without speculative technology <a id="cite-16"></a>[[16]](#ref-16). The design requirement: regimes robust to false alarms, responses proportionate and time-limited, not permanent.

## 20. Growth, concentration, moats and the adaptation gap

Treat three quantities separately: aggregate capability `Q=ΣLᵢ`, absolute differences `Lᵢ−Lⱼ`, and relative concentration `ℋ=Σ pᵢ²`, `pᵢ=Lᵢ/Q`. They move independently: equal proportional growth widens absolute gaps while concentration stays flat; decline at different rates can raise concentration while the ecosystem shrinks; one-way diffusion raises concentration with equal growth (Figure 7, E08). Concentration change obeys `ℋ̇ = (2/Q)Σ(pᵢ−ℋ)L̇ᵢ` — a participant's improvement raises concentration only if its share exceeds the index — decomposing exactly into recursive, diffusion and exogenous parts.

![Aggregate growth versus relative concentration](/img/post-singularity/F10.svg)

*Figure 7. Three counterexamples: equal proportional growth, decline with rising concentration, one-way diffusion (E08).*

For two participants with `g₁>g₂` and symmetric diffusion `d`, `ṗ=(g₁−g₂)p(1−p)+d(1−2p)`, stable at `p* = ((Δ−2d)+√(Δ²+4d²))/(2Δ)`, `Δ=g₁−g₂`. For any positive `d` the leader settles strictly below one while absolute gaps grow without bound (e.g. `g₁=0.06,g₂=0.03,d=0.02` → two-thirds). Whether that reassures depends on whether absolute or relative capability confers power — the model cannot decide. This corrects the earlier shorthand: **unequal fixed growth rates can produce persistent unequal shares under diffusion; leadership-dependent compounding is required for the particular symmetry-breaking tipping discussed next, not for all durable inequality.**

If the growth gap scales with the lead, `g₁−g₂=2γ_L(2p−1)`, then `ṗ=(2p−1)[2γ_L p(1−p)−d]`, and symmetry breaks exactly when `γ_L>2d` — below it balance, above it small leads grow into durable concentration settling at `½(1+√(1−2d/γ_L))`, still below one. Noisy finite-horizon runs rise gradually across the threshold (E14). A related network result (identical linear systems, symmetric diffusion, algebraic connectivity versus growth spectral abscissa; derivation and tests in E08, Section 12 of the consolidated notebook) says nothing about relative concentration or heterogeneous asymmetric forcing — do not generalise it beyond its stated two-participant, constant symmetric diffusion, finite-rate assumptions.

The race is also multi-level (governments, companies, employers, investors, infrastructure, citizens): captured benefits, diffuse harms, shared catastrophe probability (E09). Actors capturing benefits while bearing little harm accelerate well past the social optimum; citizens bearing catastrophe risk do not accelerate at all. Internalising own harms from zero to one cuts acceleration ~40% and catastrophe 32%→21%, but welfare stays below optimum (~4% catastrophe) — making each pay its own harms does not solve a shared worst risk.

Governance levers (E11) from a baseline where restraint fails (required 0.998 vs available 0.922 under noisy monitoring): better verification (higher detection, fewer false alarms) and halving diffusion half-lives each restore restraint; together lower requirement to 0.64. Liability restores too (0.901) only if fines persist after collapse (else 0.983). Compute caps on compounding and benefit sharing help directionally but not enough alone at tested params. More frequent rounds raise available discount (0.973) but leave noisy requirement unchanged — frequency without better monitoring does not help. Illustrative comparative statics, not policy estimates; diffusion mandates carry unpriced misuse risk.

If capability production automates, the binding constraint may move to institutions. With transformation `𝒯`, preparedness `𝒮`, gap `G=𝒯−𝒮`, `Ṡ=η[𝒯−𝒮]₊+β_AI I_AI`, quadrupling responsiveness more than halves the ten-year gap (21.9→10.0); resource-limited AI assistance helps much less (20.6); cross-sector speeds differ threefold; exponential versus linear technology paths differ sixteenfold for same slow institutions (E12, conceptual indices — orderings only). Autor's substitution/complementarity/task-creation account is why `𝒮` can rise <a id="cite-30"></a>[[30]](#ref-30), the strongest argument against one-way loss.

![Societal adaptation](/img/post-singularity/F16.svg)

*Figure 8. The adaptation gap under exponential transformation for slow, accelerated, AI-assisted and resource-limited AI-assisted institutions (E12). Conceptual indices.*

Existing research, preserved: racing erodes safety and rhetoric can create the race <a id="cite-17"></a>[[17]](#ref-17) <a id="cite-18"></a>[[18]](#ref-18); race timescale decides whether regulation helps <a id="cite-19"></a>[[19]](#ref-19); trust-dilemma and stag-hunt readings conditional on verification <a id="cite-20"></a>[[20]](#ref-20) <a id="cite-21"></a>[[21]](#ref-21); corporate races as PD/coordination/chicken with externality wedges <a id="cite-22"></a>[[22]](#ref-22); RAND's Rideout targeting overwhelming-leader expectations rather than winning <a id="cite-23"></a>[[23]](#ref-23); continuous versus discontinuous takeoff <a id="cite-24"></a>[[24]](#ref-24) and growth modes <a id="cite-25"></a>[[25]](#ref-25); open/closed lags (Epoch ~3 months 2025, ~4 months since Jan 2026) <a id="cite-27"></a>[[27]](#ref-27) <a id="cite-28"></a>[[28]](#ref-28) examined next; compute controls <a id="cite-29"></a>[[29]](#ref-29).

Opposing work at strongest form: Brands argues catastrophic-instability fears are overblown and which country leads matters greatly <a id="cite-31"></a>[[31]](#ref-31) — if relative position confers durable leverage the framework understates leading stakes. Discontinuous-takeoff views hold some threshold (e.g. autonomous AI research) could step-change `γ`; there premise 1 fails exactly when it matters. Faster diffusion is not unconditionally good — it spreads dangerous capabilities too, unpriced here.

Fourteen experiments (E01–E14) implement the above; E02–E04 share one script and the single consolidated notebook covers all. They separate analytical identities, propositions under assumptions, numerical checks, and simulations/estimates. A simulation confirming its own equation is not world evidence. Every simulation figure uses illustrative named parameters; only Figure 11 uses data.

The most discriminating experiment (E14) runs four frameworks over 200 seeds: B1 terminal race with threshold-conferred advantage; B2 continuous diffusion; B3 recursive ecosystem with leadership compounding; B4 recursive with bottlenecks and adaptation. B1 incentive climbs into the threshold, median crossing 81 months, final relative gap 0.66; B2 gap stays ~0.03. B3 at base (compounding 0.05/month below twice diffusion 0.06) ends 0.07; raising compounding past the tipping lifts it (0.33 at 0.08/month). B4 bottlenecks hold 0.04 and shrink peak adaptation gap from ~29 (B3) to under 6; B1's post-threshold surge leaves ~119. Signatures are partly by construction — B1's spike from discounting a fixed prize, lock-in from switching diffusion off at the threshold, B4's small gap from capping aggregate capability. What the runs add is shape and timing under shared parameters. The testable separation: terminal race predicts a frontier gap widening sharply and persistently near some capability threshold; continuous competition predicts a bounded fluctuating gap. Predictions like "faster diffusion reduces acceleration incentive" hold under both views and cannot test between them.

What data show so far (E13, Epoch official file, 135 model versions to September 2025, 63 open-weight): open frontier trailed closed by median 5.7 months (10–90% range 2–14; 10.3 in 2024, 4.9 in 2025; 7.5 counting only unrestricted-licence open; vertical gap 5.9 index points ≈4.6 months at closed-frontier progress rate). Descriptive only. Epoch's own headline from the same file is ~3 months (different averaging; later estimate ~4 months on newer data). The file contains no open-weight release after July 2025, so the lag rises at the window end for that reason. **A four-month lag is not a four-month diffusion half-life** — constant lag and exponential decay imply different present values; benchmark equivalence is not cost, distribution or exclusive economic value equivalence. Using the lag as `λ` would silently substitute one quantity for another; it is not done. Estimating `λ` needs data on how long exclusive revenue or strategic advantage persists. Nor could recursive compounding be identified causally — public data cannot separate genuine feedback from larger budgets, more researchers, better external models or benchmark-method change; the closed-frontier running maximum flattening then rising steeply over 2023–2025 cannot establish `φ>0`.

![Open versus closed frontier gap](/img/post-singularity/F14.svg)

*Figure 11. Open and closed frontiers on the Epoch Capabilities Index and the open-weight lag. Data: Epoch AI, models to September 2025. The lag rises at the window end partly because the file contains no open-weight release after July 2025. Descriptive; not a diffusion half-life (E13).*

## Part IV — A different research direction

## 21. An experimental microscope for intelligence

Do not begin the next book with an enormous opaque system. Begin with environments small enough for exact inspection, controlled intervention, deterministic replay, counterfactuals, transparent resource accounting and explicit controls: cellular automata, graph worlds, abstract program worlds, hidden-state systems, changing-rule environments, computational resource systems, algebraic and compositional rule worlds. Avoid imposing human physical intuitions on all environments — the system should meet computational relationships not expressed as familiar objects.

Initial question: can a system with fixed underlying model weights acquire mechanisms that measurably improve its ability to learn unfamiliar computational environments? The outcome is not better performance on already-seen environments but improved acquisition in genuinely held-out ones.

Compare arms with explicit resource budgets: (A) fixed model, no retained experience; (B) plus additional inference computation; (C) plus persistent memory; (D) plus reusable abstraction discovery; (E) plus causal experimentation; (F) plus retained improvements to the learning process. Control for model capability, inference tokens, tool calls, observations, experiments, computation, human assistance, memory size, prior knowledge and evaluation exposure. Measure unfamiliar-skill acquisition, prediction and intervention accuracy, sample efficiency, transfer, changed-rule adaptation, learning cost, family-level generalisation, and the causal contribution of retained modifications.

## 22. Detecting rather than declaring properties

Follow *Digital Life*: do not award a general-intelligence label for implementing a learning module, world model, memory, abstraction mechanism or self-improvement loop. Require matched nulls and alternative explanations.

| Proposed property | Evidence required |
|---|---|
| Learning | Experience changes later performance |
| Transfer | Acquired knowledge helps unfamiliar tasks |
| Abstraction | A discovered representation stays useful across structurally different environments |
| Causal understanding | Intervention predictions beat correlation-only controls |
| Recursive generalisation | Retained modifications improve subsequent unfamiliar acquisition |
| Discovery | Useful relationships arise without being individually supplied |

The next book should not define a final AGI architecture in advance. It should investigate increasingly general mechanisms, preserve negative results, and not award points toward an AGI label. A system might demonstrate meaningful computational properties even where the stronger interpretation fails — that is part of the result.

## 23. What would falsify this interpretation?

The framework weakens under: (1) a broadly capable system with indispensable capabilities coordinated specialised systems cannot reproduce at comparable cost; (2) a frontier gap widening sharply and persistently near some capability level (terminal-race signature) rather than staying bounded; (3) leads proving durable for years regardless of diffusion (exclusive compounding outrunning diffusion durably).

Premise 2 in strong form weakens under: one-off level effects rather than cumulative feedback from AI-assisted research gains; capability and productivity growth returning to earlier exponential trends; apparent acceleration dissolving once measured against spending, validation quality and human effort. METR's rising-but-not-accelerating index and Althoff et al.'s calibration already point that way.

## 24. Introducing Digital Intelligence

The proposed research book is:

**Digital Intelligence: From First Principles**
*An Experimental Search for Generality in Computational Systems*

It asks what computational mechanisms support generalisation without assuming digital generality must reproduce human cognition — the *Digital Life* relationship applied to mind:

| Digital Life | Digital Intelligence |
|---|---|
| What constitutes life in computation? | What constitutes generality in computation? |
| Biology is evidence, not specification | Human cognition is evidence, not specification |
| Experimental microscopes for emergence | Experimental microscopes for generalisation |
| Causal ancestry | Causal acquisition of capability |
| History dependence | Learning and experience transfer |
| Organisational self-conditioning | Learning-process self-improvement |
| Detecting life-like properties | Detecting intelligence-like properties |
| Refusing premature biological labels | Refusing premature AGI labels |

The exciting question is whether we can construct a system whose ability to learn unfamiliar things improves over time, rather than one that merely becomes better at what it already does — without needing to settle the definition of AGI in advance. This is a proposed programme, not a completed book; no new repository, experiments or publication are created here.

## 25. Conclusion

Humanity may already have acquired the means to amplify intelligence at extraordinary scale without reproducing the mechanisms of human cognition. The first achievement may be sufficient to transform civilisation. The second — discovering what makes intelligence general — remains an open scientific question.

Removing the finish line does not remove the dilemma. It changes what the dilemma is about: whether exclusive compounding outruns diffusion, whether defection can be seen as well as whether it pays, whether verification survives false alarms, whether concentration follows absolute or relative capability, and whether institutions can move as fast as the advantages erode. None of this requires AGI to exist, and none requires the strong singularity to be proven.

When diffusion outruns compounding, no lead stays exclusive and capability stops being something one actor can hoard. The question that matters then is not who arrives first, but how long any lead stays exclusive and whether our institutions can move as fast as it erodes.

We may already have discovered how to amplify intelligence without discovering how to make intelligence general. Perhaps the next step is not to build a machine that resembles a human mind, but to discover what intelligence can become within computation itself.

## Reproducibility {#reproducibility}

Every source was checked against its publisher or repository page; about half could be checked only at abstract level, and the verified ledger records which. Epoch AI's data file was downloaded directly and its checksum recorded. All results come from the POST-SINGULARITY-01 research package: models, fourteen experiments, 93 automated tests (including symbolic verification of every closed form), result files with provenance, and the scripts that generate every figure. Deterministic re-runs reproduce identical results.

All fourteen experiments (E01–E14; E02–E04 share one script) are available in one consolidated public notebook. Each experiment is a clearly labelled section (E01–E14 preserved) stating the research question, model, parameters, implementation, outputs, interpretation and limitations. The original thirteen `notebooks/post-singularity/*.ipynb` research notebooks remain accessible for provenance; the consolidated notebook is the reader-facing companion.

| Companion | GitHub | Colab |
|---|---|---|
| `notebooks/post/beyond-agi-post-singularity.ipynb` — complete computational companion (E01–E14) | [View on GitHub](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/beyond-agi-post-singularity.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post/beyond-agi-post-singularity.ipynb) |

The notebook is self-contained and runs in Google Colab with only NumPy, SciPy, pandas and Matplotlib. It embeds the exact model, experiment and figure code (including the Epoch AI CSV with checksum `4b92ab83…1884c`, 427 rows, 136 with ECI, retrieved 2026-12-02) and generates its own figures. Illustrative simulations use the named parameters in their captions; only E13 uses empirical data (models to September 2025). Threshold-crossing in finite simulations is reported as numerical evidence consistent with divergence, not proof of finite-time blow-up.

## References

<a id="ref-1"></a>
**[1]** Lisa Abraham, Joshua Kavner and Alvin Moon, [A Prisoner's Dilemma in the Race to Artificial General Intelligence](https://doi.org/10.7249/RRA4245-1), RAND Corporation, RR-A4245-1, December 2025. [↩](#cite-1)

<a id="ref-2"></a>
**[2]** K. Eric Drexler, [Reframing Superintelligence: Comprehensive AI Services as General Intelligence](https://ora.ox.ac.uk/objects/uuid:9c05427a-6390-4b42-9c55-ee45f73a26ad), Future of Humanity Institute, University of Oxford, technical report, 2019. [↩](#cite-2)

<a id="ref-3"></a>
**[3]** Vernor Vinge, [The Coming Technological Singularity: How to Survive in the Post-Human Era](https://ntrs.nasa.gov/citations/19940022856), *Vision-21* symposium, NASA Lewis Research Center, 1993. [↩](#cite-3)

<a id="ref-4"></a>
**[4]** Philippe Aghion, Benjamin F. Jones and Charles I. Jones, [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928), NBER Working Paper 23928, 2017; published in *The Economics of Artificial Intelligence: An Agenda*, 2019. [↩](#cite-4)

<a id="ref-5"></a>
**[5]** Tom Davidson, Basil Halperin, Thomas Houlden and Anton Korinek, [When Does Automating AI Research Produce Explosive Growth? Feedback Loops in Innovation Networks](https://doi.org/10.3386/w35155), NBER Working Paper 35155, 2026. [↩](#cite-5)

<a id="ref-6"></a>
**[6]** Charles I. Jones and Christopher Tonetti, [Past Automation and Future AI: How Weak Links Tame the Growth Explosion](https://doi.org/10.3386/w36050), NBER Working Paper 36050, November 2026. [↩](#cite-6)

<a id="ref-7"></a>
**[7]** Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu and Zhengyao Jiang, [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457), arXiv:2609.26457, September 2026 (preprint). [↩](#cite-7)

<a id="ref-8"></a>
**[8]** Megan Kinniment et al., [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), METR, 20 November 2026. [↩](#cite-8)

<a id="ref-9"></a>
**[9]** Lukas Althoff, Basil Halperin, Brian Jabarian, Andrew Koh, Arjun Ramani, Philip Trammell, Parker Whitfill and Cheryl Wu, [The Economics of Recursive Self-Improvement](https://digitaleconomy.stanford.edu/publication/the-economics-of-recursive-self-improvement/), working paper, July 2026. [↩](#cite-9)

<a id="ref-10"></a>
**[10]** Drew Fudenberg and Eric Maskin, The Folk Theorem in Repeated Games with Discounting or with Incomplete Information, [*Econometrica* 54(3), 533–554](https://www.jstor.org/stable/1911307), 1986. [↩](#cite-10)

<a id="ref-11"></a>
**[11]** Philip Root, [Equilibrium Strategies on the Path to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4788-1.html), RAND Corporation, PE-A4788-1, June 2026. [↩](#cite-11)

<a id="ref-12"></a>
**[12]** Philippe Aghion, Christopher Harris, Peter Howitt and John Vickers, Competition, Imitation and Growth with Step-by-Step Innovation, [*Review of Economic Studies* 68(3), 467–492](https://econpapers.repec.org/RePEc:oup:restud:v:68:y:2001:i:3:p:467-492.), 2001. [↩](#cite-12)

<a id="ref-13"></a>
**[13]** Edward J. Green and Robert H. Porter, Noncooperative Collusion under Imperfect Price Information, [*Econometrica* 52(1), 87–100](https://www.jstor.org/stable/1911462), 1984. [↩](#cite-13)

<a id="ref-14"></a>
**[14]** Elias Fernández Domingos and The Anh Han, [Falling Behind Drives Unsafe Development in an Idealised AI Race Experiment](https://arxiv.org/abs/2607.26034), arXiv:2607.26034, July 2026 (preprint). [↩](#cite-14)

<a id="ref-15"></a>
**[15]** Mauricio Baker, Gabriel Kulp, Oliver Marks, Miles Brundage and Lennart Heim, [Verifying International Agreements on AI: Six Layers of Verification for Rules on Large-Scale AI Development and Deployment](https://arxiv.org/abs/2507.15916), arXiv:2507.15916, 2025. [↩](#cite-15)

<a id="ref-16"></a>
**[16]** Ben Harack, Robert F. Trager et al., [Verification for International AI Governance](https://www.oxfordmartin.ox.ac.uk/publications/verification-for-international-ai-governance), Oxford Martin AI Governance Initiative, July 2025. [↩](#cite-16)

<a id="ref-17"></a>
**[17]** Stuart Armstrong, Nick Bostrom and Carl Shulman, [Racing to the precipice: a model of artificial intelligence development](https://doi.org/10.1007/s00146-015-0590-y), *AI & Society* 31(2), 201–206, 2016. [↩](#cite-17)

<a id="ref-18"></a>
**[18]** Stephen Cave and Seán S. Ó hÉigeartaigh, [An AI Race for Strategic Advantage: Rhetoric and Risks](https://doi.org/10.1145/3278721.3278780), *Proceedings of AIES 2018*, 36–40. [↩](#cite-18)

<a id="ref-19"></a>
**[19]** The Anh Han, Luís Moniz Pereira, Francisco C. Santos and Tom Lenaerts, [To regulate or not: a social dynamics analysis of the race for AI supremacy](https://arxiv.org/abs/1907.12393), arXiv:1907.12393, 2019. [↩](#cite-19)

<a id="ref-20"></a>
**[20]** Corin Katzke and Gideon Futerman, [The Manhattan Trap: Why a Race to Artificial Superintelligence is Self-Defeating](https://arxiv.org/abs/2501.14749), arXiv:2501.14749, 2024 (preprint). [↩](#cite-20)

<a id="ref-21"></a>
**[21]** Craig Martin and Michael J. Kelly, [A Game-Theory Basis for U.S.-China Cooperation on AI Governance (Part I)](https://www.justsecurity.org/164387/game-theory-basis-us-china-cooperation-ai/), *Just Security*, 17 November 2026. [↩](#cite-21)

<a id="ref-22"></a>
**[22]** Bruno Biais, Augustin Landier and Xavier Vives, [The Simple Game Theory of AI Races](https://blog.iese.edu/xvives/files/2026/11/AI-races.pdf), November 2026. [↩](#cite-22)

<a id="ref-23"></a>
**[23]** David R. Frelinger and Karl P. Mueller, [The AGI Rideout Strategy for Reducing Strategic Risk and Promoting Stability in the Transition to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4347-1.html), RAND Corporation, PE-A4347-1, April 2026. [↩](#cite-23)

<a id="ref-24"></a>
**[24]** Paul Christiano, [Takeoff speeds](https://sideways-view.com/2018/02/24/takeoff-speeds/), *The Sideways View*, 24 February 2018. [↩](#cite-24)

<a id="ref-25"></a>
**[25]** Robin Hanson, [Economic Growth Given Machine Intelligence](https://mason.gmu.edu/~rhanson/aigrow.pdf), working paper, undated. [↩](#cite-25)

<a id="ref-26"></a>
**[26]** Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl Guo, David Atkinson, Neil Thompson and Jaime Sevilla, [Algorithmic progress in language models](https://doi.org/10.52202/079017-1856), *Advances in Neural Information Processing Systems 37* (NeurIPS 2024). [↩](#cite-26)

<a id="ref-27"></a>
**[27]** Luke Emberson, [Open-weight models lag state-of-the-art by around 3 months on average](https://epoch.ai/data-insights/open-weights-vs-closed-weights-models), Epoch AI, October 2025. [↩](#cite-27)

<a id="ref-28"></a>
**[28]** Jack Edwards and Luke Emberson, [Open models lag state-of-the-art closed models by 4 months](https://epoch.ai/data-insights/open-closed-eci-gap), Epoch AI, May 2026. [↩](#cite-28)

<a id="ref-29"></a>
**[29]** Ananthi Al Ramiah, Raymond Koopmanschap, Josh Thorsteinson, Sadruddin Khan, Jim Zhou, Shafira Noh, Joep Meindertsma and Farhan Shafiq, [Toward a Global Regime for Compute Governance: Building the Pause Button](https://arxiv.org/abs/2506.20530), arXiv:2506.20530, 2025. [↩](#cite-29)

<a id="ref-30"></a>
**[30]** David H. Autor, [Why Are There Still So Many Jobs? The History and Future of Workplace Automation](https://doi.org/10.1257/jep.29.3.3), *Journal of Economic Perspectives* 29(3), 3–30, 2015. [↩](#cite-30)

<a id="ref-31"></a>
**[31]** Hal Brands, [Don't Sweat the AGI Race: Why Concerns About Catastrophic Instability Are Overblown](https://www.rand.org/pubs/perspectives/PEA4188-1.html), RAND Corporation, PE-A4188-1, September 2025. [↩](#cite-31)

<a id="ref-32"></a>
**[32]** François Chollet, [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547), arXiv:1911.01547, 2019. [↩](#cite-32)

<a id="ref-33"></a>
**[33]** Shane Legg and Marcus Hutter, [Universal Intelligence: A Definition of Machine Intelligence](https://doi.org/10.1007/s11023-007-9079-x), *Minds and Machines* 17(4), 391–444, 2007. [↩](#cite-33)

<a id="ref-34"></a>
**[34]** DeepSeek-AI, [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437), arXiv:2412.19437, December 2024 (2.788M H800 GPU-hours for reported stages, about $5.576M at assumed $2/hr; excludes prior research, ablations, salaries and hardware). [↩](#cite-34)

<a id="ref-35"></a>
**[35]** Alexander Novikov et al. (Google DeepMind), [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://github.com/google-deepmind/alphaevolve), 2025 (announced 14 May 2025; internal system at launch, without independent external validation). [↩](#cite-35)

<a id="ref-36"></a>
**[36]** Yann LeCun, [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf), Version 0.9.2, Courant Institute / Meta FAIR, 27 June 2022. [↩](#cite-36)

<a id="ref-37"></a>
**[37]** Mahmoud Assran et al., [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243), arXiv:2301.08243, 2023 (I-JEPA). [↩](#cite-37)

<a id="ref-38"></a>
**[38]** Mahmoud Assran et al., [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985), arXiv:2506.09985, 2025 (V-JEPA 2024; V-JEPA 2 June 2025, >1M hours video plus images, action-conditioned planning head). [↩](#cite-38)

<a id="ref-39"></a>
**[39]** Chelsea Finn, Pieter Abbeel and Sergey Levine, [Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks](https://arxiv.org/abs/1703.03400), ICML 2017. [↩](#cite-39)

<a id="ref-40"></a>
**[40]** Kevin Ellis et al., [DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning](https://doi.org/10.1145/3453483.3454080), *PLDI 2021*. [↩](#cite-40)

<a id="ref-41"></a>
**[41]** Rui Wang, Joel Lehman, Jeff Clune and Kenneth O. Stanley, [Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions](https://arxiv.org/abs/1901.01753), arXiv:1901.01753, 2019. [↩](#cite-41)

<a id="ref-42"></a>
**[42]** Marcus Hutter, *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*, Springer, 2005. [↩](#cite-42)

<a id="ref-43"></a>
**[43]** Jürgen Schmidhuber, Gödel Machines: Fully Self-Referential Optimal Universal Self-Improvers, in *Artificial General Intelligence*, Springer, 2007 (first proposed 2003). [↩](#cite-43)
