+++
title = "Beyond AGI: Technological Competition in a Post-Singularity World"
date = '2026-12-02T10:00:00Z'
draft = true
description = "What happens to the AI race if AGI is not a destination and the singularity is already under way? A diffusion-adjusted extension of RAND's AGI prisoner's dilemma, explored with fourteen reproducible experiments."
tags = ["AI", "AGI", "Singularity", "Game Theory", "AI Governance", "Research"]
categories = ["Research"]
author = "Ernan Hughes"
thumbnail = '/img/post-singularity/F01.png'
+++

*Recursive improvement, technological diffusion, strategic cooperation and societal adaptation*

**Research identifier:** POST-SINGULARITY-01 · **Type:** theoretical and computational research with a critical literature review · **Code and notebooks:** see [Reproducibility](#reproducibility)

## 1. What if we have already crossed the singularity?

What if the race to artificial general intelligence is a race towards something that does not exist? And what if the technological singularity, which so much of the AI industry describes as a future event, is already under way?

These are not rhetorical questions. They change the mathematics. The most influential strategic models of AI competition, including RAND's *A Prisoner's Dilemma in the Race to Artificial General Intelligence* <a id="cite-1"></a>[[1]](#ref-1), are built around a finish line: someone reaches AGI first and collects a prize that the loser does not. A race needs a destination, and the value of winning depends on what happens when you arrive.

This article removes the finish line and asks what is left. It keeps RAND's structure, replaces the terminal prize with a stream of advantage that diffuses to competitors and may compound for the leader, and follows the consequences through repeated games, innovation networks, concentration, externalities and institutional adaptation. Every closed form is checked symbolically, every result comes from code you can run, and every experiment is published as a notebook.

The central result is simple to state. **The strategic danger of AI competition depends less on whether AGI exists than on the race between two rates: how fast an exclusive advantage spreads to others, and how fast it compounds for its holder.** Without a known finish line, competition is an indefinitely repeated game in which restraint can be self-enforcing, a standard result that RAND's own model already uses. What this article adds is how demanding that is: it depends on how long an exclusive advantage persists, so faster diffusion lowers the bar and exclusive compounding raises it. When compounding comes close to outrunning diffusion and discounting together, the old race returns without needing AGI at all.

## 2. Two alternative premises

The article explores two premises. They are working assumptions, not findings, and the experiments do not prove them.

**Premise 1: AGI is not a distinct technological destination.** Artificial capability is treated as a multidimensional portfolio (reasoning, coding, planning, perception, experimentation, verification, coordination of other systems) with no universal threshold separating "narrow" from "general". Drexler's *Comprehensive AI Services* <a id="cite-2"></a>[[2]](#ref-2) is the closest precursor: broad capability from coordinated specialised services rather than one general agent. Premise 1 goes further and removes the destination itself. It does not cap capability, and it does not deny that particular capabilities can have strategically important jumps.

**Premise 2: we have already entered a distributed singularity.** I made the informal case for this in [The Singularity Is Here](/post/singularity/). Here it needs a definition that 1985 would fail. Compilers compiled their successors and CAD tools designed the chips that ran the next CAD tools, so "AI contributes to building AI" is too easy a test. I use a stricter condition. Let \(K\) be a normalised index of productive research capability with

$$\frac{dK}{dt}=\kappa K^{1+\phi}.$$

With \(\phi<0\) growth is subexponential, with \(\phi=0\) it is ordinary exponential growth, and with \(\phi>0\) the proportional growth rate itself rises with capability. The scenario assumption is that \(\phi>0\) has held over an empirically meaningful interval in a significant part of the innovation network. Vinge's original essay already allowed for a singularity arising from networks of systems rather than one superhuman machine <a id="cite-3"></a>[[3]](#ref-3).

The two premises are logically independent. A general system could arrive without explosive feedback, and explosive feedback could arise without a general system. The scenario examined here is the lower-right cell of Figure 1.

![Four worlds defined by AGI and the singularity](/img/post-singularity/F01.svg)

*Figure 1. AGI and the singularity are independent propositions. This article examines the singularity-without-AGI cell. Conceptual figure.*

Most of what follows needs only premise 1, and much of it needs less: it applies whenever technological improvements create changing rather than terminal advantages. That includes a world in which AGI eventually arrives but does not confer a permanent lead.

## 3. Why a singularity does not require AGI

Economic growth theory reached this conclusion before the AI industry did. Aghion, Jones and Jones showed that growth singularities can arise without full automation, while warning that growth may be limited by what is essential and hard to improve <a id="cite-4"></a>[[4]](#ref-4). Davidson, Halperin, Houlden and Korinek derive a condition under which automating AI research produces explosive growth in an innovation network: growth explodes when technological and economic feedback loops together outweigh diminishing returns to ideas. In their calibrated simulation, fully automating software research plus about 5% of other research tasks produces a singularity within six years, and bottlenecks do not overturn this if automation advances fast enough <a id="cite-5"></a>[[5]](#ref-5). Jones and Tonetti, calibrating to the historical record of US automation, find that growth can accelerate and even explode but that "weak links" (tasks still done by people) tame it <a id="cite-6"></a>[[6]](#ref-6).

To see how feedback across domains can produce superexponential growth without a general agent, I use a deliberately simple innovation network (Figure 2): algorithms, software, research productivity, evaluation, hardware and deployment, each with knowledge stock \(K_i\),

$$\dot K_i=b_iR_i\prod_j K_j^{\beta_{ij}}-\mu_iK_i .$$

This is my own specification, not a reproduction of Davidson et al.'s model. In the symmetric case without depreciation (\(\mu=0\)) it collapses exactly to the single-stock model with \(1+\phi=\sum_j\beta_j\), so it diverges in finite time precisely when the feedback exponents sum to more than one. (With depreciation it also needs research output to exceed depreciation at the starting point.) For heterogeneous networks I tested 400 random six-sector networks: in every case where the spectral radius of the exponent matrix (roughly, whether feedback around the network's loops amplifies more than it decays) was more than 0.1 away from one, the stocks crossed both of the simulation's divergence thresholds (a numerical stand-in for finite-time blow-up) exactly when it exceeded one. The five disagreements all sat within 0.01 of the boundary, where a finite simulation cannot tell very fast growth from blow-up (E07). That is a numerical regularity for this specification, not a theorem. The point it illustrates is that no node needs to be general for the network to be explosive. Every sector in Figure 2 has diminishing returns on its own.

![A distributed innovation network](/img/post-singularity/F02.svg)

*Figure 2. Feedback runs between technological domains rather than through one agent. Arrow width is the cross-sector exponent (E07).*

The same mathematics also shows how fragile the strong claim is. Under identical starting conditions, saturation, rising research difficulty or a cap on how strongly capability feeds back (compute and energy) each remove the finite-time divergence entirely, while depreciation and experimental delays, at the strengths modelled, only postpone it (Figure 3); stronger depreciation would remove it too. Which of these binds first in reality is an empirical question, and the evidence is mixed. In one eight-day run, a research agent found seven successive improvements to its own code, and the resulting agent matched or beat a strong human-engineered agent on four held-out benchmarks <a id="cite-7"></a>[[7]](#ref-7); and METR finds task horizons doubling roughly every 3.6 months, yet METR's own capability index shows no strong acceleration across public frontier models <a id="cite-8"></a>[[8]](#ref-8). Althoff and colleagues' back-of-the-envelope calibration concludes that current feedback loops are strengthening but not yet self-sustaining <a id="cite-9"></a>[[9]](#ref-9). Premise 2 is therefore a scenario, and I treat it as one.

It is still the premise I would bet on. Aggregate indices average over the whole economy, and a feedback loop can be strong in one part of the network long before it shows up in the total. The part where it is most plausible now is the loop between code generation, automated evaluation and the optimisation of the software and kernels that train and serve models: each improvement there makes the next one cheaper to find and faster to verify, and the systems doing the work are increasingly the products of the same loop. A positive feedback exponent in that sub-network would be invisible in GDP and only faintly visible in a capability index, in the same way the early industrial revolution was invisible in national accounts for decades. That is my wager. The rest of this article does not depend on winning it.

![Resource-constrained innovation trajectories](/img/post-singularity/F13.svg)

*Figure 3. The same superexponential core (\(\phi=0.3\), formal divergence at 66.7 months) under different constraints. Depreciation and delay postpone divergence (to about 134 and 145 months); saturation, rising difficulty and capped feedback remove it (E10).*

## 4. Reconsidering the RAND prisoner's dilemma

RAND's model is short and precise, and its details matter. Two countries choose Baseline or Accelerated development. \(A\) is the value of arriving first, \(B\) the value of arriving second, \(x\) the probability that a cautious country still arrives first against an accelerating rival, and \(c\) a catastrophic or systemic risk cost paid by **both** countries whenever **either** accelerates. Writing Baseline as cooperation, the expected stage payoffs are

$$R=\tfrac12(A+B),\quad T=(1-x)A+xB-c,\quad S=xA+(1-x)B-c,\quad P=\tfrac12(A+B)-c .$$

RAND's headline condition is that the game is a prisoner's dilemma when

$$(0.5-x)(A-B)>c .$$

A natural worry is that this single inequality only says unilateral acceleration beats mutual restraint, and that a prisoner's dilemma needs the full ordering \(T>R>P>S\). In RAND's structure the worry is unfounded, and the reason is instructive. Three identities hold exactly:

$$T-R=(0.5-x)(A-B)-c,\qquad R-P=c,\qquad P-S=(0.5-x)(A-B).$$

Because the risk cost is shared, \(P-S=(T-R)+c\), so with \(c>0\) the single condition delivers the entire prisoner's-dilemma ordering. When it fails but \((0.5-x)(A-B)\) is still positive (the usual case, with \(A>B\) and \(x<0.5\)), the game is a stag hunt, which RAND calls a coordination game: mutual restraint and mutual acceleration are both equilibria, and restraint is better for both. When \((0.5-x)(A-B)<0\), restraint dominates outright. I checked all three cases against the full payoff ordering on random parameter draws, including \(A<B\), with no mismatches (E01 and the test suite). The shortcut is not general, though. If mutual acceleration carries more risk than unilateral acceleration, the same inequality can describe a game of chicken, so any extension has to classify games from the full ordering.

Two things in RAND's model carry the strategic weight: the shared cost \(c\), and the prize gap \(A-B\). The rest of this article is about what happens to \(A-B\) when there is no finish line.

## 5. From a terminal race to continuous competition

Without a terminal milestone, being first does not deliver a permanent prize. It delivers an *exclusive advantage* that others gradually acquire through replication, distillation, publication, open-weight releases and the movement of people. Let that advantage be a flow \(v(t)\), measured in utility per month, eroded by diffusion at rate \(\lambda\) and possibly reinforced for its holder by exclusive recursive compounding at rate \(\gamma\):

$$\frac{dv}{dt}=(\gamma-\lambda)v,\qquad v(t)=v_0e^{(\gamma-\lambda)t}.$$

With a continuous discount rate \(r\), the discounted value of the advantage is

$$F=\int_0^\infty v_0e^{-(\lambda+r-\gamma)t}\,dt=\frac{v_0}{\lambda+r-\gamma},\qquad \gamma<\lambda+r .$$

Substituting \(F\) for RAND's prize gap gives the diffusion-adjusted acceleration condition

$$(0.5-x)\,\frac{v_0}{\lambda+r-\gamma}>c .$$

In one line this says that faster diffusion directly shrinks the incentive to accelerate, and exclusive compounding enlarges it. As \(\gamma\) approaches \(\lambda+r\) the infinite-horizon value diverges. That divergence does not mean infinite real-world value; it means the linear model has left its domain and a finite horizon or saturation must be modelled. The finite-horizon value is \(F_H=v_0(e^{kH}-1)/k\) with \(k=\gamma-\lambda-r\), which stays finite and is computed stably near \(k=0\).

## 6. Diffusion versus recursive compounding

A worked example makes the magnitudes concrete. Take an initial advantage of 100 utility units per month, a six-month diffusion half-life (\(\lambda=\ln 2/6\approx0.116\) per month), a 1% monthly discount rate and a three-year horizon. All values below were recomputed independently and checked against numerical quadrature (E02).

| Compounding \(\gamma\) | \(v\) at 6 mo | 12 mo | 24 mo | 36 mo | 36-month value, undiscounted | 36-month value, discounted | Infinite-horizon value, discounted |
|---|---|---|---|---|---|---|---|
| 0 | 50.0 | 25.0 | 6.3 | 1.6 | 852 | 788 | 797 |
| 0.03 / month | 59.9 | 35.8 | 12.8 | 4.6 | 1,115 | 1,013 | 1,047 |
| 0.14 / month | 115.8 | 134.1 | 179.9 | 241.4 | 5,776 | 4,725 | undefined |

With pure diffusion the advantage halves every six months. Modest compounding stretches the net half-life to about eight months. At 14% a month, compounding beats diffusion and the lead doubles every 28 months; it also exceeds \(\lambda+r\), so the infinite-horizon value is undefined.

![Pure diffusion versus recursive compounding](/img/post-singularity/F05.svg)

*Figure 4. Exclusive advantage under diffusion alone, with modest compounding, with compounding exactly matching diffusion, and with compounding outrunning it (E04).*

Mapping the diffusion-adjusted RAND condition across diffusion half-lives and compounding rates gives a phase diagram (Figure 5). Below the boundary the game is a stag hunt and restraint is an equilibrium; above it, unilateral acceleration pays. The boundary moves with \(x\), \(c\) and \(v_0\), none of which is observed, so its location is illustrative. Its shape is not: slow diffusion and strong exclusive compounding are what turn a coordination problem into a prisoner's dilemma.

![Acceleration-incentive phase diagram](/img/post-singularity/F07.svg)

*Figure 5. Where unilateral acceleration pays, by diffusion half-life and compounding rate, for \(x=0.2\), \(c=300\), \(v_0=100\) (E04).*

## 7. Why continuous competition may enable cooperation

It is tempting to read "the dilemma becomes continuous" as bad news. Standard game theory often says the opposite. A finitely repeated prisoner's dilemma with a known last round unravels by backward induction. An indefinitely repeated one can sustain cooperation by trigger strategies when players are patient enough <a id="cite-10"></a>[[10]](#ref-10). None of this is new to the AI-race literature: RAND's report already analyses grim-trigger cooperation when each round has some chance of AGI not arriving [[1]](#ref-1). Later RAND work reaches a more pessimistic conclusion. Root models a finite sequence of rounds in which advantage accumulates and raises the chance of acquiring a decisive "wonder weapon", and finds that repeated play intensifies competition rather than taming it; only a large enough accumulated catastrophic risk makes restraint attractive <a id="cite-11"></a>[[11]](#ref-11). That is exactly the regime the framework below predicts: a finite horizon with advantage that accumulates rather than diffuses.

The idea that imitation erodes a leader's rents and changes the incentive to race is also old. It is central to step-by-step innovation models in growth economics <a id="cite-12"></a>[[12]](#ref-12), and the use of limited punishment phases under imperfect monitoring goes back to Green and Porter <a id="cite-13"></a>[[13]](#ref-13). What this article adds is modest but, I think, useful: it applies those ideas to RAND's AGI-race structure, writes the threshold for restraint directly in terms of diffusion and compounding rates, and checks the time units and accounting that the substitution requires.

Under grim trigger (restraint until anyone accelerates, then acceleration forever), restraint is sustainable when the per-round discount factor satisfies

$$\delta\ \ge\ \delta^*=\frac{T-R}{T-P}=\frac{q}{q+p},\qquad q=T-R,\ \ p=R-P .$$

In the diffusion-adjusted game, \(q=(0.5-x)F-c\) and \(p=c\) exactly, so

$$\delta^*=1-\frac{c}{(0.5-x)F}=1-\frac{c\,(\lambda+r-\gamma)}{(0.5-x)\,v_0}.$$

The threshold falls linearly as diffusion rises and rises linearly as exclusive compounding rises, with slopes of equal size and opposite sign. If compounding approaches \(\lambda+r\), the threshold approaches one and no discount factor sustains restraint. If diffusion is fast enough that \(q\le0\), restraint is already an equilibrium of the stage game and no punishment is needed.

Three technical points determine whether this substitution is legitimate. First, the construction follows RAND: in every decision round of length \(\tau\) months some exclusive advantage of size \(v_0\) is created whatever the players do, and acceleration changes only who is likely to get it (and imposes the shared cost). \(F\) is the present value of the stream created in one round, measured from that round. Second, the per-round discount factor is \(\delta=\rho e^{-r\tau}\), with \(\rho\) the probability that the interaction continues, so time units are consistent; this assumes that streams already created keep paying after the strategic interaction ends. Third, durable advantages must not be counted twice. Because the advantage dynamics are linear, streams created in different rounds add up independently, and booking each stream to the round that created it matches an explicit integration of the summed stock to within \(10^{-15}\) relative error (E05). That check confirms the implementation of a linearity argument rather than providing independent evidence; the reduced form is exact under linearity. It is not exact under saturation: when compounding is logistic, the linear \(F\) overstated the value of a lead by between about 1.2 and 4 times in the cases tested.

![Diffusion and compounding effects on cooperation](/img/post-singularity/F09.svg)

*Figure 6. The grim-trigger threshold \(\delta^*\) across diffusion half-lives and compounding rates, with three-month decision rounds. The orange line marks where \(\delta^*\) equals the available discount factor (0.941); below it, restraint is self-enforcing (E05).*

For a six-month half-life the threshold is 0.74 without compounding, 0.80 with 3% monthly compounding and 0.86 with 6%. With a twelve-month half-life it rises to 0.86, 0.92 and 0.98. With a three-month half-life it drops to 0.50, 0.56 and 0.62. The comparative statics are the result: **in continuous competition, the threshold for restraint rises with the effective persistence of an advantage, \(1/(\lambda+r-\gamma)\), relative to the cost of acceleration per unit of advantage, \(c/v_0\).** Faster diffusion lowers it and exclusive compounding raises it, one for one.

The behavioural evidence is suggestive rather than conclusive. Fernández Domingos and Han ran a pre-registered experiment with an uncertain time horizon (the closest laboratory analogue to "no finish line"). Their pre-registered hypothesis about risk levels was not supported, but exploratory analyses found that unsafe choices tracked competitive position: being ahead reduced unsafe play and falling behind increased it <a id="cite-14"></a>[[14]](#ref-14). Leads that do not compound, and gaps that diffuse away, take the edge off exactly that pressure.

### Monitoring is where cooperation actually fails

The threshold above assumes defection is seen. With imperfect monitoring (detection probability \(\pi\) when someone defects, false-alarm probability \(\epsilon\) when nobody does) grim trigger requires

$$\delta\ \ge\ \frac{q}{(\pi-\epsilon)\,p+q(1-\epsilon)} ,$$

which reduces to \(q/(q+p)\) when monitoring is perfect. In the base case (six-month half-life, 3% compounding) the perfect-monitoring threshold of 0.80 rises to 0.84 with perfect detection and a 5% false-alarm rate, and with a 10% false-alarm rate no discount factor below one works unless detection exceeds roughly 50% (E06). Grim trigger is also brittle in a way the threshold hides. With a 3% false-alarm rate, cooperation under grim trigger survives on average only 17% of 200 rounds, because a single false accusation ends it forever. A forgiving strategy that punishes for exactly as long as needed to deter (nine rounds here, computed from the exact value recursion with false alarms included) keeps cooperation going 79% of the time. A strategy tournament on a canonical prisoner's dilemma with implementation errors tells the same story: at 5% error, mutual cooperation is 56% under grim trigger, 75% under tit-for-tat and around 90% under generous tit-for-tat or win-stay-lose-shift.

Verification research is moving in a useful direction here. Recent work describes six largely independent verification layers for agreements on large-scale AI development <a id="cite-15"></a>[[15]](#ref-15), though many of those technologies have yet to be built or stress-tested; an Oxford analysis concludes that many agreements are verifiable without speculative technology <a id="cite-16"></a>[[16]](#ref-16). The model adds a design requirement: verification regimes need to be robust to false alarms, and responses need to be proportionate and time-limited, not permanent.

## 8. Technological growth versus technological concentration

Discussions of AI leadership routinely treat three quantities as one:

- **aggregate capability**, \(Q=\sum_iL_i\): how powerful the ecosystem is becoming;
- **absolute differences**, \(L_i-L_j\): how far apart participants are;
- **relative concentration**, \(\mathcal H=\sum_ip_i^2\) with \(p_i=L_i/Q\): how much of the ecosystem's capability particular participants control.

They move independently. If every participant improves at the same proportional rate, absolute gaps grow without limit while concentration does not change at all. If every participant declines at a different rate, concentration can rise while the ecosystem shrinks. One-way diffusion, where one participant absorbs from others but does not leak, raises concentration even with equal growth (Figure 7).

![Aggregate growth versus relative concentration](/img/post-singularity/F10.svg)

*Figure 7. Three counterexamples: equal proportional growth, decline with rising concentration, and one-way diffusion (E08).*

The change in concentration obeys an exact identity that makes these distinctions computable:

$$\dot{\mathcal H}=\frac{2}{Q}\sum_i(p_i-\mathcal H)\,\dot L_i .$$

A participant's improvement raises concentration only if its share is above the concentration index itself. Because the identity is linear in \(\dot L_i\), it decomposes concentration changes exactly into contributions from recursive improvement, diffusion and exogenous innovation (E08).

For two participants with growth rates \(g_1>g_2\) and symmetric diffusion \(d\), the faster grower's share obeys

$$\dot p=(g_1-g_2)p(1-p)+d(1-2p),$$

with a single stable equilibrium

$$p^*=\frac{(\Delta-2d)+\sqrt{\Delta^2+4d^2}}{2\Delta},\qquad \Delta=g_1-g_2 .$$

For any positive diffusion the leader's share settles strictly below one, even though, while both participants are growing, the absolute gap grows without bound (Figure 8). With \(g_1=0.06\), \(g_2=0.03\) and \(d=0.02\) per month, the share settles at two-thirds. Whether that is reassuring depends on whether power follows absolute or relative capability, which the model cannot decide.

![Two-participant leadership dynamics](/img/post-singularity/F11.svg)

*Figure 8. Shares converge to an interior equilibrium for any positive diffusion (E08).*

Durable concentration needs more than a faster growth rate. It needs compounding that depends on leadership itself. If the leader's growth advantage scales with its lead, \(g_1-g_2=2\gamma_L(2p-1)\) for some leadership-dependent compounding rate \(\gamma_L\), the share equation becomes \(\dot p=(2p-1)[2\gamma_L p(1-p)-d]\), and the symmetric outcome becomes unstable exactly when \(\gamma_L>2d\). Below that threshold competition stays balanced; above it, small leads grow into durable concentration, with the leader's share settling at \(\tfrac12\bigl(1+\sqrt{1-2d/\gamma_L}\bigr)\), which is still below one. In noisy finite-horizon simulations the rise across the threshold is gradual rather than sharp (E14).

A related network result needs care. In identical linear systems connected by symmetric diffusion, absolute differences die out when diffusion is strong enough relative to each participant's own growth (the precise condition compares the graph's algebraic connectivity with the spectral abscissa of the growth matrix; the derivation and tests are in notebook 07). It says nothing about relative concentration, heterogeneous actors or persistent asymmetric forcing.

## 9. What the existing research tells us

The research falls into four groups. The verified ledger, which records how each source was checked, is published alongside the code.

**Strategic competition and safety.** Racing erodes safety investment, and more competitors or more enmity make it worse <a id="cite-17"></a>[[17]](#ref-17); race rhetoric can itself create the race <a id="cite-18"></a>[[18]](#ref-18). Evolutionary models show that the time-scale of the race decides whether regulation helps <a id="cite-19"></a>[[19]](#ref-19). Recent work disputes the prisoner's-dilemma framing and calls the race a trust dilemma <a id="cite-20"></a>[[20]](#ref-20) or a stag hunt, conditional on verification <a id="cite-21"></a>[[21]](#ref-21). Biais, Landier and Vives show that corporate AI races can be prisoner's dilemmas, coordination games or chicken depending on parameters, and that negative externalities drive private and social optima apart <a id="cite-22"></a>[[22]](#ref-22). RAND's AGI Rideout strategy explicitly targets the expectation of an "overwhelming and enduring first-mover advantage" rather than trying to win the race <a id="cite-23"></a>[[23]](#ref-23). The framework here offers one parameterisation of where each reading applies (Biais and colleagues offer another): the stag-hunt reading holds where diffusion is fast or compounding weak, the prisoner's-dilemma reading where the reverse holds.

**Recursive improvement and acceleration.** Christiano's distinction between continuous and discontinuous takeoff <a id="cite-24"></a>[[24]](#ref-24) and Hanson's growth-mode models <a id="cite-25"></a>[[25]](#ref-25) anticipate the continuous framing. Ho et al. estimate that the compute needed to reach a fixed language-model performance halved about every eight months between 2012 and 2023, but found compute scaling still contributed more than algorithms <a id="cite-26"></a>[[26]](#ref-26). Efficiency gains are partly spent on larger frontier models, so they do not automatically mean compute matters less.

**Diffusion and concentration.** Epoch AI estimates that open-weight models trail the closed frontier by about three months on average (2025) <a id="cite-27"></a>[[27]](#ref-27) and about four months since January 2026 <a id="cite-28"></a>[[28]](#ref-28). Section 10 examines what such a lag does and does not measure.

**Governance and economic transformation.** Verification [[15]](#ref-15) [[16]](#ref-16) and compute-based controls <a id="cite-29"></a>[[29]](#ref-29) are the main levers discussed. On labour, Autor's account of substitution, complementarity and task creation <a id="cite-30"></a>[[30]](#ref-30) is the strongest counterweight to simple displacement stories.

| Paper | What it contributed | Assumption it relies on that we drop | What survives here |
|---|---|---|---|
| Abraham, Kavner & Moon (RAND) | AGI race as PD or coordination game; repeated play | Terminal prize \(A-B\) | Whole structure, with \(F\) for \(A-B\) |
| Armstrong, Bostrom & Shulman | Racing erodes safety | Winner-take-all first AI | Holds where leads are durable (low \(\lambda\), high \(\gamma\)) |
| Fernández Domingos & Han | Falling behind drives unsafe play | — | Position-dependent incentives under uncertain horizon |
| Katzke & Futerman; Martin & Kelly | Trust dilemma; stag hunt | PD framing | The stag-hunt region of Figure 5 |
| Biais, Landier & Vives | Corporate races, externalities, fines vs monitoring | — | Externality wedge; monitoring design |
| Davidson et al.; Aghion, Jones & Jones | Explosive growth without full automation | Single sector | Network feedback (qualitatively) |
| Jones & Tonetti; Althoff et al. | Weak links; loops not yet self-sustaining | Unbounded acceleration | Constraints and the case against premise 2 |
| Epoch AI | 3–4 month open/closed lag | Durable lead | Bounded lag, with caveats |

Opposing work deserves its strongest form. Brands argues that fears of catastrophic instability are overblown and that it matters a great deal which country leads <a id="cite-31"></a>[[31]](#ref-31); if relative position confers durable geopolitical leverage, my framework understates the stakes of leading. Discontinuous-takeoff views hold that some capability threshold (autonomous AI research, for example) could produce a step change in \(\gamma\); in that world premise 1 fails at exactly the moment it matters. And faster diffusion is not unconditionally good. It spreads dangerous capabilities as well as useful ones, and none of the models here prices misuse risk.

## 10. The results of our computational experiments

Fourteen experiments (E01–E14) implement the models above; E02–E04 share one script and the thirteen notebooks listed under Reproducibility cover all of them. They separate four kinds of claim: analytical identities, propositions derived under stated assumptions, numerical demonstrations that check an implementation, and simulations or estimates that explore what the models imply. A simulation that confirms the equation it was built from is not evidence about the world, and none is presented as such. Every simulation figure below uses illustrative parameters named in its caption or notebook; only Figure 11 uses data.

**Comparing four frameworks.** The most important experiment (E14) runs four frameworks with identical base parameters over 200 random seeds: B1, a terminal race with a capability threshold that confers a decisive advantage; B2, continuous competition with diffusion; B3, a recursive ecosystem in which the leader compounds; and B4, the recursive ecosystem with shared physical bottlenecks and institutional adaptation.

![Terminal versus continuous competition](/img/post-singularity/F04.svg)

*Figure 9. In a terminal race (B1) the incentive to accelerate grows as the threshold approaches and the frontier gap locks in after it. Under continuous competition (B2) both stay bounded. 200 seeds, shared parameters (E14).*

The frameworks produce different signatures. In B1 the acceleration incentive climbs steadily as the threshold approaches and the relative gap widens sharply after it is crossed (median crossing at 81 months; final relative gap 0.66). In B2 the gap stays near 0.03. At its base parameters B3 does not tip: leadership-dependent compounding (0.05 a month) is below twice the diffusion rate (0.06), and the gap ends at 0.07. Raising compounding past that threshold produces the predicted tipping, with the final gap rising to 0.33 at 0.08 a month. B4's bottlenecks hold the gap at 0.04 and shrink the peak adaptation gap from about 29 in B3 to under 6 index points. B1's peak adaptation gap is far larger, about 119, because the winner's post-threshold surge outruns institutions entirely.

![Summary comparison of the four baselines](/img/post-singularity/F17.svg)

*Figure 10. Final relative gap, final concentration and peak adaptation gap for the four frameworks (E14).*

These signatures are partly assumptions of each framework rather than outputs: B1's incentive spike follows from discounting a fixed prize, its lock-in from switching diffusion off at the threshold, and B4's small adaptation gap from capping aggregate capability. What the simulations add is the shape and timing of each signature under shared parameters. Together they give the framework a prediction that separates it from the terminal-race view. Under a terminal race the frontier gap should widen sharply and persistently near a capability threshold. Under continuous competition it should stay bounded and fluctuate. Several predictions, such as "faster diffusion reduces the incentive to accelerate", hold under both views and therefore cannot test either.

**What the data show so far.** I measured the open/closed frontier lag from Epoch AI's published capability-index data (E13): 135 model versions released up to September 2025, of which 63 open-weight, using Epoch's official file. Between January 2024 and September 2025 the open-weight frontier trailed the closed frontier by a median of 5.7 months in time, with a 10–90% range of 2 to 14 months. The number moves with the choices made: the median was 10.3 months in 2024 and 4.9 months in 2025, and 7.5 months if only models with unrestricted licences count as open. Measured vertically, the average gap was 5.9 index points, about 4.6 months at the closed frontier's rate of progress. These figures are descriptive. Epoch's own headline estimate from this same file is about three months, so the difference comes mainly from method (a daily-grid horizontal lag here, a different averaging there); its later estimate, on newer data, is about four months [[27]](#ref-27) [[28]](#ref-28).

![Open versus closed frontier gap](/img/post-singularity/F14.svg)

*Figure 11. Open and closed frontiers on the Epoch Capabilities Index and the open-weight time lag (E13). Data: Epoch AI, models to September 2025. The lag rises at the end of the window partly because the file contains no open-weight release after July 2025.*

The lag is bounded and fluctuating, which is what B2–B4 predict, but this is weak evidence because B1 predicts the same thing before any threshold is reached. More importantly, **a four-month capability lag is not a four-month diffusion half-life.** A constant four-month lag and an exponential decay with a four-month half-life imply different present values for a lead. Capability equivalence on a benchmark index is not the same as replicating cost, deployment, distribution or exclusive economic value. Using the lag as \(\lambda\) would silently substitute one quantity for another, and I have not done so. Estimating \(\lambda\) properly needs data on how long exclusive revenue or strategic advantage actually persists.

Nor could I identify recursive compounding causally. Public data cannot separate genuine feedback (advantages producing further exclusive advantages) from bigger compute budgets, more researchers, better external models or changes in benchmark methods. The closed frontier on the index flattens and then rises steeply over 2023–2025, but a running maximum of a modelled index cannot establish \(\phi>0\).

## 11. Economic externalities and the distribution of intelligence

The race is not only between countries. Governments, AI companies, employers, research organisations, investors, infrastructure owners and citizens each capture different benefits from acceleration and bear different shares of its costs. This is a public-bad game, and experiment E09 models it with captured benefits, diffuse harms and a shared catastrophe probability.

![Multi-level benefits and externalities](/img/post-singularity/F15.svg)

*Figure 12. Privately and socially optimal acceleration by actor, and welfare as actors internalise more of the harms they cause (E09). Illustrative parameters; the mechanism, not the magnitudes, is the result.*

Actors that capture benefits while bearing little of the harm accelerate well beyond the social optimum, and citizens, who bear most of the catastrophe risk and capture little, do not accelerate at all. Raising the share of their own harms that actors internalise from zero to one cuts total acceleration by about 40% and catastrophe probability from 32% to 21%, but welfare stays below the social optimum, where catastrophe probability is about 4%. Making each actor pay for its own harms does not solve a problem whose worst risk is shared by everyone.

The governance experiment (E11) asks which levers make restraint self-enforcing when monitoring is imperfect. In a baseline where restraint fails (required discount factor 0.998 against an available 0.922), better verification (higher detection, fewer false alarms) and halving diffusion half-lives each restore it; together they lower the requirement to 0.64. Liability restores it too (0.901), but only if fines keep being levied after cooperation collapses; if they lapse with the agreement, the requirement stays at 0.983. Compute caps on exclusive compounding and benefit sharing move the threshold in the right direction but not far enough on their own at these parameters. Making decision rounds more frequent raises the available discount factor (to 0.973) but leaves the noisy-monitoring requirement unchanged, so it does not help unless monitoring improves too. These are comparative statics on illustrative parameters, not policy estimates, and diffusion mandates carry misuse risks the model does not capture.

## 12. The societal adaptation gap

If capability production is increasingly automated, the binding constraint may move from technology to institutions. Define a conceptual adaptation gap \(G(t)=\mathcal T(t)-\mathcal S(t)\) between normalised technological transformation \(\mathcal T\) and institutional preparedness \(\mathcal S\), with

$$\dot{\mathcal S}=\eta\,[\mathcal T-\mathcal S]_+ + \beta_{AI}\, I_{AI} ,$$

where \(\eta\) is how fast institutions catch up and \(I_{AI}\) is AI-assisted institutional capacity. AI can help close the gap it opens.

![Societal adaptation](/img/post-singularity/F16.svg)

*Figure 13. The adaptation gap under exponential transformation for slow, accelerated, AI-assisted and resource-limited AI-assisted institutions (E12). Conceptual indices, not measurements.*

Under exponential transformation, quadrupling institutional responsiveness more than halves the gap after ten years (from 21.9 to 10.0 index points). AI assistance helps, but much less when it is resource-limited (20.6). Across sectors that adapt at different speeds the gaps differ by a factor of three. The shape of the technology path matters even more: the same slow institutions face a gap sixteen times larger under exponential than under linear transformation. The indices are not measured, so only these orderings are meaningful. Autor's evidence that automation also complements labour and creates tasks [[30]](#ref-30) is the reason \(\mathcal S\) can rise at all, and it is the strongest argument against treating the gap as a one-way loss.

## 13. What would falsify this interpretation?

The framework would be weakened by:

1. a single broadly capable system with indispensable capabilities that coordinated specialised systems cannot reproduce at comparable cost;
2. a frontier gap that widens sharply and persistently near some capability level, rather than staying bounded (the terminal-race signature);
3. leads that prove durable regardless of diffusion, meaning exclusive compounding outruns diffusion for years.

Premise 2 would be weakened by AI-assisted research gains that turn out to be one-off level effects rather than cumulative feedback, by capability and productivity growth returning to earlier exponential trends, and by apparent acceleration that disappears once measured against spending, validation quality and human effort. METR's capability index, rising but not accelerating, and Althoff et al.'s calibration already point some way in that direction.

## 14. Implications for governments and society

Four implications follow if the framework is right.

First, **measure diffusion and compounding, not proximity to AGI.** The quantities that decide whether the race is a prisoner's dilemma or a stag hunt are how long advantages stay exclusive and whether they compound. Neither is currently measured well, and both are measurable in principle.

Second, **design verification for false alarms.** In continuous competition, cooperation is more likely to die from a mistaken accusation than from a lack of incentive. Proportionate, time-limited responses preserve cooperation that grim responses destroy.

Third, **watch concentration, not just capability.** Aggregate acceleration, absolute gaps and relative concentration are different problems requiring different responses. The dangerous case is compounding that depends on leadership itself, which tips once it outruns twice the diffusion rate.

Fourth, **invest in the speed of institutions.** Nobody controls the shape of the technology curve, which in the adaptation model matters most. Institutional speed is the lever that can be pulled: for a given technology path, quadrupling institutional responsiveness cut the gap by more than half, far more than resource-limited AI assistance did. The indices are conceptual, so this is an ordering, not a measurement.

## 15. Conclusion

What if the most important strategic question is not who creates AGI first, but whether human institutions can adapt to a world in which the production of economically valuable cognitive capability is increasingly automated?

Removing the finish line does not remove the dilemma. It changes what the dilemma is about. In the models here, the incentive to race depends on whether exclusive compounding outruns diffusion, cooperation depends as much on how well defection can be seen as on how much it pays, and the gap between technology and institutions depends heavily on how fast institutions can move. None of this requires AGI to exist, and none of it requires the singularity to be proven. If the second premise is right, these questions are no longer about the future.

When diffusion outruns compounding, no lead stays exclusive for long and capability stops being something one actor can hoard. The question that matters then is not who arrives first, but how long any lead stays exclusive and whether our institutions can move as fast as it erodes.

The race to artificial general intelligence may be a race without a destination. The singularity may be a transition without a starting gun. The greatest challenge may not be creating intelligence, but learning to live in a world where access to intelligence is no longer scarce.

## Reproducibility {#reproducibility}

Every source was checked against its publisher or repository page; about half could be checked only at abstract level, and the verified ledger records which. Epoch AI's data file was downloaded directly and its checksum recorded. All results in this article come from the POST-SINGULARITY-01 research package: models, fourteen experiments, 93 automated tests (including symbolic verification of every closed form), result files with provenance, and the scripts that generate every figure. Deterministic re-runs reproduce identical results.

| Notebook | GitHub | Colab |
|---|---|---|
| Reproducing the RAND AGI-race game | [01-rand-baseline.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/01-rand-baseline.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/01-rand-baseline.ipynb) |
| From a terminal prize to a stream of advantage | [02-continuous-payoffs.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/02-continuous-payoffs.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/02-continuous-payoffs.ipynb) |
| When does unilateral acceleration pay? | [03-diffusion-and-compounding.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/03-diffusion-and-compounding.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/03-diffusion-and-compounding.ipynb) |
| Why removing the finish line can help cooperation | [04-repeated-games.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/04-repeated-games.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/04-repeated-games.ipynb) |
| Imperfect verification and false accusations | [05-verification.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/05-verification.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/05-verification.ipynb) |
| Superexponential growth without a general agent | [06-innovation-networks.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/06-innovation-networks.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/06-innovation-networks.ipynb) |
| Growth is not concentration | [07-technological-concentration.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/07-technological-concentration.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/07-technological-concentration.ipynb) |
| Captured benefits, shared harms | [08-externalities.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/08-externalities.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/08-externalities.ipynb) |
| Bottlenecks and finite-time divergence | [09-resource-constraints.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/09-resource-constraints.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/09-resource-constraints.ipynb) |
| Which levers make restraint self-enforcing? | [10-governance.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/10-governance.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/10-governance.ipynb) |
| The adaptation gap | [11-societal-adaptation.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/11-societal-adaptation.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/11-societal-adaptation.ipynb) |
| How far behind are open models? | [12-empirical-diffusion.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/12-empirical-diffusion.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/12-empirical-diffusion.ipynb) |
| Terminal race or continuous competition? | [13-comparative-framework.ipynb](https://github.com/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/13-comparative-framework.ipynb) | [Open in Colab](https://colab.research.google.com/github/ernanhughes/programmer.ie.notebooks/blob/main/notebooks/post-singularity/13-comparative-framework.ipynb) |

Each notebook is self-contained and runs in Google Colab with only NumPy, SciPy, pandas and Matplotlib.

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
