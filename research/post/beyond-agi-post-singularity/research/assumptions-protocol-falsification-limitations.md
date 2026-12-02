# Assumptions, experimental protocol, falsification criteria and limitations

## A. Working assumptions (scenario, not findings)

1. **No distinct AGI destination.** Artificial capability is a multidimensional portfolio with no
   universal threshold separating narrow from general intelligence. Individual capabilities may
   still have strategically significant transitions.
2. **A distributed singularity is underway (scenario).** Defined operationally as a sustained
   positive feedback exponent (φ > 0 in dK/dt = κK^{1+φ}) over an empirically meaningful interval
   in a significant part of the innovation network. AI-assisted innovation and recursive
   improvement are necessary but not sufficient; compilers and CAD already satisfied those.
3. **Linear advantage dynamics** (M2–M3) for the strategic analysis, with saturation explored separately.
4. **Two-player symmetric stage games** for E01–E06 and E11.
5. All non-empirical parameter values are illustrative.

Most strategic results (E02–E06, E08, E11) need only assumption 1 or, more weakly, that
improvements yield changing rather than terminal advantages. They hold if AGI eventually emerges
but does not confer a permanent lead.

## B. Experimental protocol (summary; per-experiment detail in each script's docstring)

| ID | Question | Hypothesis / null | Evidence type | Seeds / runs |
|---|---|---|---|---|
| E01 | Which games arise in RAND's structure? | PD iff margin > 0 | identity + exhaustive check | 100k random draws, seed 0 |
| E02 | Value of streams vs terminal prize | Table reproduces analytically | identity + quadrature | deterministic |
| E03 | Leadership value vs λ, γ | F decreasing in λ, increasing in γ | identity | deterministic |
| E04 | Diffusion vs compounding regimes; acceleration phase | Boundary at (0.5−x)F = c | identity | deterministic |
| E05 | Cooperation thresholds; accounting; strategies under noise | δ* falls with λ, rises with γ / null: independent | proposition + simulation | tournament seed 20261202, 300 matches/pair |
| E06 | Imperfect verification | Noise raises δ*; grim brittle | proposition + MC | seed 11, 2,000 runs |
| E07 | Innovation-network divergence | Σβ > 1 (symmetric); ρ(β) > 1 (heterogeneous) | proposition + numerical | seed 3, 400 networks |
| E08 | Growth vs concentration | Identity; p* < 1 for d > 0 | identity + proposition | seed 42 / 1 |
| E09 | Externalities | Private ≠ social optimum | illustrative | seed 9, 20,000 draws |
| E10 | Constraints | Some constraints remove divergence | simulation | deterministic, dt checks |
| E11 | Governance levers | Which levers restore restraint | illustrative | deterministic |
| E12 | Adaptation | Institutional speed dominates | illustrative | deterministic |
| E13 | Open/closed lag | Bounded lag | empirical (provisional) | bootstrap seed 13, 500 |
| E14 | B1–B4 signatures | B1 gap widens after threshold; B2–B4 bounded | simulation | seeds 1000–1199 |

Controls: B2 (no compounding) is the control for B3; unconstrained growth is the control for E10;
perfect monitoring is the control for E06; γ = 0 is the control for E04/E05.

A simulation that confirms the equation it was built from is not independent evidence. Such
checks are labelled "numerical demonstration" and serve only to validate the implementation.

## C. Falsification criteria

The framework (premise 1 + continuous-competition analysis) would be weakened by:
1. Evidence that a single broadly capable system possesses indispensable capabilities that
   coordinated specialised systems cannot reproduce at comparable cost.
2. A widening frontier gap: if the open/closed (or leader/follower) capability lag grows sharply
   and persistently near some capability level, rather than staying bounded and fluctuating, the
   terminal-race signature (B1) fits better than B2–B4.
3. Evidence that leads are durable regardless of diffusion (λ small relative to γ for years).

Premise 2 (distributed singularity) would be weakened by:
4. Sustained AI-assisted research improvements that are one-off level effects rather than
   cumulative feedback (local exponent φ ≈ 0 or negative).
5. Return of measured capability and productivity growth to prior exponential trends after AI
   adoption (METR's capability index currently shows no strong acceleration).
6. Apparent research acceleration disappearing once measured against expenditure, validation
   quality and human intervention (cf. Althoff et al. 2026).

The discriminating prediction (point 2) is the one where the frameworks disagree; H1-type
predictions (diffusion lowers incentives) hold in both.

## D. Limitations

- Strategic models are two-player and symmetric; real competition involves many firms and states
  with asymmetric x, c and payoffs.
- F assumes linear dynamics; saturation reduces the value of leads (E05), and leadership reversals
  need a full dynamic game we have not solved.
- The diffusion rate λ is not observed. Epoch's lag measures capability equivalence on a modelled
  index, not exclusive value. Our E13 uses a provisional, web-transcribed data extract to Sep 2025.
- The innovation network is our own specification. The ρ(β) > 1 regularity is numerical.
- Externality, governance and adaptation parameters are illustrative; magnitudes are not
  interpretable.
- Faster diffusion is not unconditionally good: it spreads dangerous capabilities too. None of our
  models prices misuse risk from diffusion.
- No causal identification of recursive compounding was possible with available public data.
