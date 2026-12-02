# Literature synthesis — POST-SINGULARITY-01

Source-level detail and verification status are in `evidence-ledger.md`. This document groups
the literature into four themes and records, for each work, what survives under our framework.

## Theme 1 — Strategic competition, cooperation and safety

RAND's report [Abraham et al. 2025] formalises the US–China race as a prisoner's dilemma when
(0.5−x)(A−B) > c and as a coordination (stag-hunt) game otherwise, and already discusses repeated
play, grim trigger and the folk theorem. Earlier work [Armstrong et al. 2016] showed that more
competitors and more enmity reduce safety investment, and [Cave & Ó hÉigeartaigh 2018] argued
that race rhetoric itself creates risk. Recent work disputes the PD framing: a trust dilemma
[Katzke & Futerman 2024], a stag hunt [Martin & Kelly 2026], or a set of games whose type depends
on parameters, with negative externalities that make private and social optima diverge [Biais,
Landier & Vives 2026]. RAND's own later work extends to repeated games, wonder weapons and
preemption [Root 2026] and proposes a strategy aimed at expectations of an enduring first-mover
advantage rather than at winning [Frelinger & Mueller 2026]; [Brands 2025] argues instability
fears are overblown and that relative position matters. Evolutionary models show the race's time
horizon determines whether regulation helps [Han et al. 2019], and a pre-registered experiment
finds unsafe choices track strategic position under an uncertain horizon — falling behind raises
unsafe play, leading lowers it [Fernández Domingos & Han 2026].

**Our position.** We do not claim repeated play is new. The contribution is to tie the stage
game's temptation to *measurable* persistence of advantage: δ* = 1 − c/((0.5−x)F) with
F = v₀/(λ+r−γ). This makes the PD-vs-stag-hunt question, and the sustainability of restraint, a
question about diffusion and compounding rates.

## Theme 2 — Recursive improvement and technological acceleration

Vinge [1993] described several routes to a singularity, including networked systems.
Christiano [2018] distinguished continuous from discontinuous takeoff. Hanson [undated working
paper] modelled growth-mode transitions with machine intelligence. Aghion, Jones and Jones
[2017/2019] showed singularities can arise without full automation but that growth may be limited
by essential, hard-to-improve tasks. Davidson et al. [2026] derive a condition for explosive growth
in an innovation network. Jones and Tonetti [2026] find that weak links moderate the explosion.
Althoff et al. [2026] put RSI into elasticities and judge current loops not yet self-sustaining.
Direct evidence of bounded recursive research improvement exists [Srikanth et al. 2026; Chen et
al. 2026], and METR [2026] reports fast doubling of task horizons but no strong acceleration in its
capability index. Ho et al. [2024] show algorithmic efficiency gains (~8-month halving) but larger
contributions from compute.

**Our position.** Premise 2 ("we have crossed the singularity") is retained as a scenario
assumption defined as a sustained positive feedback exponent (φ > 0) over a meaningful interval in
a significant part of the innovation network. The literature shows feedback exists; it does not
show φ > 0 economy-wide. Our models show what the premise implies, not that it is true.

## Theme 3 — Technological diffusion and concentration

Epoch AI estimates open-weight models trail the closed frontier by ~3 months (2025) and ~4 months
(2026) on its capability index. Biais et al. note that distillation shortens leads. Standard
concentration measurement (Herfindahl–Hirschman) separates relative concentration from absolute
differences.

**Our position.** A capability lag is not a diffusion half-life or the duration of exclusive
economic value; we keep them distinct (E13). Diffusion rate is the variable that most directly
moves the incentive to accelerate and the threshold for restraint.

## Theme 4 — Governance, economic transformation and institutional adaptation

Verification is feasible for many agreement types without speculative technology [Harack et al.
2025]; six largely independent layers are proposed [Baker et al. 2025]; compute-based controls
target physical foundations [Al Ramiah et al. 2025]. On labour, automation substitutes and
complements, and creates tasks [Autor 2015].

**Our position.** Under continuous competition the binding constraint shifts towards verification
design (false-alarm robustness) and institutional adaptation speed.

## Synthesis table

| Paper | Original contribution | Assumption challenged | What survives under our framework | Limitation |
|---|---|---|---|---|
| Abraham, Kavner, Moon (RAND 2025) | AGI race as PD / coordination game; repeated play | Terminal prize A−B | Entire payoff structure; with F for A−B it becomes diffusion-dependent | Two actors; no diffusion; no calibration |
| Armstrong, Bostrom, Shulman (2016) | Racing erodes safety | Winner-take-all first AI | Safety erosion when exclusive advantage is large (low λ or high γ) | Stylised; single discrete prize |
| Cave & Ó hÉigeartaigh (2018) | Race rhetoric creates risk | — | Fully; continuous framing may reduce rhetorical pressure | Qualitative |
| Han et al. (2019) | Race horizon governs regulation | Known finish | Horizon effect maps onto λ, γ | Evolutionary, abstract |
| Fernández Domingos & Han (2026) | Falling behind drives unsafe play | — | Position-dependent incentives under uncertain horizon | Lab experiment, small stakes |
| Katzke & Futerman (2024) | Trust dilemma | PD framing | Consistent with stag-hunt region of E01/F07 | Assumes decisive ASI |
| Martin & Kelly (2026) | Stag hunt with verification | PD framing | Our F07 shows where the stag-hunt region lies | Commentary |
| Root (RAND 2026) | Repeated games, wonder weapons, preemption | — | Repeated-game logic; adds diffusion lever | Not reviewed in full text |
| Frelinger & Mueller (RAND 2026) | AGI Rideout | Enduring first-mover advantage | Strongly consistent | Strategy, not model |
| Brands (RAND 2025) | Instability fears overblown | — | Opposing view on relative position | Does not model diffusion |
| Biais, Landier, Vives (2026) | Corporate races, externalities, fines vs monitoring | — | Externality wedge (E09), monitoring (E06) | Static games |
| Drexler (2019) | CAIS: services, not agents | Unified general agent | Premise 1 rests on it | Pre-LLM |
| Vinge (1993) | Singularity pathways | — | Network pathway | Speculative |
| Christiano (2018) | Continuous takeoff | Discontinuity | Underpins B2–B4 | Essay |
| Hanson (n.d.) | Growth modes | — | Growth regime shifts | Undated working paper |
| Aghion, Jones, Jones (2017/19) | Singularity without full automation; Baumol | Full automation needed | Constraint channel (E10) | Theoretical |
| Davidson et al. (2026) | Explosive growth condition in innovation networks | Single sector | Qualitative condition only | Equations not verified by us |
| Jones & Tonetti (2026) | Weak links tame explosion | Unbounded acceleration | E10 constraints | Calibration-dependent |
| Althoff et al. (2026) | RSI as product of elasticities | — | Loops not yet self-sustaining (counter to premise 2) | Back-of-envelope |
| Ho et al. (2024) | Algorithmic efficiency ~8-month halving | — | Diffusion of efficiency gains | Pre-training only, 2012–2023 |
| Srikanth et al. (2026) | Bounded RSI in a research agent | — | Feedback exists | Single system and run |
| METR (2026) | Fast task-horizon doubling; no strong index acceleration | — | Mixed evidence on φ > 0 | Measurement getting harder |
| Epoch AI (2025, 2026) | 3–4 month open/closed lag | Durable lead | Bounded lag | Lag ≠ half-life |
| Baker et al. (2025); Harack et al. (2025) | Verification mechanisms | Unverifiable agreements | E06/E11 levers | Technologies unbuilt |
| Autor (2015) | Task creation and complementarity | Pure substitution | Adaptation channel (E12) | Pre-generative AI |
