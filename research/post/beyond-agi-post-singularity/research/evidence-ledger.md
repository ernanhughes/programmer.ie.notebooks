# Research evidence ledger — POST-SINGULARITY-01

Verification date: 2 December 2026. Method: each source was checked against its publisher or
repository landing page (and, where reachable, the full text) through web fetch. "Verified" means
title, authors, date and identifier were confirmed at a primary or publisher source. Findings
summarised here come from those pages, not from the AI-generated conversation that seeded the
project. Where only an abstract was reachable, that is stated.

Status key: **V** verified at primary source · **V-abs** verified, abstract only ·
**P** partially verified · **X** could not be verified (excluded).

| # | Source | Status | Used for |
|---|---|---|---|
| 1 | Abraham, Kavner, Moon — RAND RR-A4245-1 | V (full text) | E01, E05, article §4–§5 |
| 2 | Drexler — Reframing Superintelligence | V | Premise 1 positioning |
| 3 | Vinge — The Coming Technological Singularity | V | Singularity definitions |
| 4 | Aghion, Jones, Jones — AI and Economic Growth | V-abs | Growth without full automation |
| 5 | Davidson, Halperin, Houlden, Korinek — NBER w35155 | V-abs (equations NOT accessed) | Qualitative explosive-growth condition only |
| 6 | Srikanth et al. — Recursive self-improvement of AI research agents | V-abs | Bounded RSI evidence |
| 7 | Jones, Tonetti — NBER w36050 | V-abs | Weak-link counterargument |
| 8 | Katzke, Futerman — The Manhattan Trap | V-abs | Trust-dilemma framing |
| 9 | Martin, Kelly — Just Security, Part I | V | Stag-hunt framing |
| 10 | Fernández Domingos, Han — arXiv 2607.26034 | V-abs | Behavioural evidence |
| 11 | Ho et al. — Algorithmic progress in language models | V (NeurIPS 2024) | Compute vs algorithms |
| 12 | Armstrong, Bostrom, Shulman — Racing to the Precipice | V | Safety under racing |
| 13 | Cave, Ó hÉigeartaigh — An AI Race for Strategic Advantage | V | Race narratives |
| 14 | Christiano — Takeoff speeds | V (secondary index + original URL) | Continuous takeoff |
| 15 | Hanson — Economic Growth Given Machine Intelligence | P (no date on PDF) | Growth modes |
| 16 | Autor — Why Are There Still So Many Jobs? | V | Task creation |
| 17 | Han, Pereira, Santos, Lenaerts — To regulate or not | V (arXiv v2) | Evolutionary dynamics, time horizon |
| 18 | Emberson — Open-weight models lag ~3 months (Epoch, 2025) | V | E13 |
| 19 | Edwards, Emberson — Open models lag ~4 months (Epoch, 2026) | V | E13 |
| 20 | Frelinger, Mueller — AGI Rideout (RAND PE-A4347-1) | V-abs | Positioning |
| 21 | Root — Equilibrium Strategies on the Path to AGI (RAND PE-A4788-1) | V (full text via fetch) | Opposing repeated-game result |
| 22 | Brands — Don't Sweat the AGI Race (RAND PE-A4188-1) | V | Opposing view |
| 23 | Biais, Landier, Vives — The Simple Game Theory of AI Races | V (full text summary) | Externalities, corporate races |
| 24 | Althoff et al. — The Economics of Recursive Self-Improvement | V-abs | RSI elasticities |
| 25 | Baker et al. — Verifying International Agreements on AI | V-abs | Verification layers |
| 26 | Al Ramiah et al. — Toward a Global Regime for Compute Governance | V-abs | Compute governance |
| 27 | Harack et al. — Verification for International AI Governance (Oxford) | V-abs | Replaces unverifiable source (see X1) |
| 28 | Kinniment et al. — METR Q4 2026 capability update | V | Acceleration evidence |
| 29 | Chen, Wang, Qu — RSI survey (arXiv 2607.07663) | V-abs | Verification hierarchy |
| 30 | Fudenberg, Maskin (1986) — folk theorem | Standard reference (cited by RAND) | Repeated games |
| 31 | Aghion, Harris, Howitt, Vickers (2001) — step-by-step innovation, imitation | V (RePEc, Harvard DASH) | Imitation-lag precedent |
| 32 | Green, Porter (1984) — collusion under imperfect price information | V (Econometric Society, JSTOR 1911462) | Imperfect-monitoring precedent |
| X1 | "International AI Governance Under Incomplete Information" | **X** — no matching publication found | Excluded; replaced by #27 |
| X2 | DOI 10.1080/0020174X.2026.2757100 (link in conversation) | **X** — DOI did not resolve | Excluded |
| X3 | DOI 10.1016/j.futures.2025.103563 (link in conversation) | **X** — publisher page returned no content | Excluded |

---

## 1. RAND RR-A4245-1
- **Full title:** A Prisoner's Dilemma in the Race to Artificial General Intelligence
- **Authors:** Lisa Abraham, Joshua Kavner, Alvin Moon
- **Date / publisher:** 1 December 2025, RAND Corporation (research report, web-only, 25 pp.)
- **Identifier:** https://doi.org/10.7249/RRA4245-1 ; https://www.rand.org/pubs/research_reports/RRA4245-1.html
- **Type / review:** Institutional research report (RAND internal QA; not journal peer review).
- **Question:** When do the US and China rationally accelerate AGI development despite shared risk?
- **Assumptions (appendix, verified):** symmetric players; actions Baseline/Accelerated; A first-mover payoff, B second-mover payoff; x ∈ (0, ½) probability a baseline country still moves first against an accelerator; c > 0 shared catastrophic cost incurred by **both** when **either** accelerates.
- **Payoff matrix (verified):** (B,B) 0.5A+0.5B each; (B,A) xA+(1−x)B−c vs (1−x)A+xB−c; (A,A) 0.5A+0.5B−c each.
- **Findings:** Prisoner's dilemma iff (0.5−x)(A−B) > c; otherwise a "coordination game" (two pure equilibria, (B,B) payoff-dominant). Chicken requires x > 0.5 and B > A or c < 0 (deemed unrealistic). Repeated-play section: historyless condition ((0.5−x)(A−B)−c)(1−p) < (C−F)p with interim payoffs C, D, E, F and per-round probability p that AGI is not developed; grim-trigger analysis; finite vs infinite play and the folk theorem. No numerical parameter values.
- **Our independent check:** In RAND's structure T−R = (0.5−x)(A−B)−c, R−P = c, P−S = (0.5−x)(A−B) (SymPy-verified). Hence with c > 0 the unilateral condition **does** imply the full PD ordering, and its negation with x < 0.5 is a **stag hunt** (RAND's "coordination game"). The commission's worry that the unilateral condition alone might not establish a PD is unfounded for RAND's model but is valid for extensions (shown with a superadditive-risk counterexample that is a game of chicken).
- **Limitations:** two actors; single shared cost; terminal prize; no diffusion; no parameter calibration.
- **Manuscript claims depending on it:** §4 reproduction; §5 extension; E01, E05.
- **Note:** RAND already analyses repeated play. Our contribution is not "adding repetition" but linking the repetition threshold to diffusion and compounding through F.

## 2. Drexler (2019)
- Reframing Superintelligence: Comprehensive AI Services as General Intelligence. K. Eric Drexler. Future of Humanity Institute, University of Oxford, Technical Report (2019). https://ora.ox.ac.uk/objects/uuid:9c05427a-6390-4b42-9c55-ee45f73a26ad. Not peer reviewed.
- Relevance: closest precursor to premise 1 (broad capability from coordinated services, no unified agent). Our premise is stronger (no distinct destination at all).

## 3. Vinge (1993)
- The Coming Technological Singularity: How to Survive in the Post-Human Era. Vernor Vinge. NASA Lewis Research Center, *Vision-21* symposium proceedings, December 1993. NTRS 19940022856. https://ntrs.nasa.gov/citations/19940022856
- Relevance: pathways to singularity include networked systems and human–computer integration, not only a single superhuman machine.

## 4. Aghion, Jones, Jones (2017/2019)
- Artificial Intelligence and Economic Growth. NBER Working Paper 23928 (October 2017); chapter in *The Economics of Artificial Intelligence: An Agenda* (2019, eds. Agrawal, Gans, Goldfarb). https://www.nber.org/papers/w23928
- Finding (abstract): AI as a further wave of automation; singularities possible in some models; Baumol-type constraint: growth may be limited by what is essential yet hard to improve.

## 5. Davidson, Halperin, Houlden, Korinek (2026)
- When Does Automating AI Research Produce Explosive Growth? Feedback Loops in Innovation Networks. NBER WP 35155, April/May 2026. https://doi.org/10.3386/w35155
- Verified: semi-endogenous growth model with an innovation network; explosive growth when combined technological and economic feedback outweighs diminishing returns; calibrated simulation in which full software-research automation plus ~5% elsewhere yields a singularity within six years. Associated simulator lists sectors S (software), H (hardware), A (TFP research), Y (output), default returns rS = 1.0, rH = 5.0, rA = 0.32.
- **Not verified:** the model's equations and the exact form of the explosive-growth theorem (PDF not reachable). **Consequence:** E07 is our own specification. We do not attribute any theorem to Davidson et al. beyond the qualitative statement above.

## 6. Srikanth et al. (2026)
- Recursive self-improvement of AI research agents. Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu, Zhengyao Jiang. arXiv:2609.26457 (22 Sep 2026). Preprint.
- Finding: AIDE² agent proposes edits to its own code, keeps improvements on hidden evaluations; seven successive improvements in an 8-day run; best agent matches/exceeds a strong human-engineered agent on four held-out benchmarks; reward-hacking rate on a held-out task family fell from 55% to 32%.
- Limitations: single system, single run; cost not reported in abstract. Evidence of *bounded* recursive improvement, not of economy-wide acceleration.

## 7. Jones and Tonetti (2026)
- Past Automation and Future AI: How Weak Links Tame the Growth Explosion. NBER WP 36050, November 2026. https://doi.org/10.3386/w36050
- Findings: capital task productivity grew ~5 pp/yr faster than labour's; calibrated model accelerates and can explode, but weak links (labour-reliant tasks) moderate the acceleration. Disclosure: Jones employed by Anthropic since June 2026, paper in personal capacity.

## 8. Katzke and Futerman (2024)
- The Manhattan Trap: Why a Race to Artificial Superintelligence is Self-Defeating. arXiv:2501.14749 (submitted 22 Dec 2024). Preprint. Argues the race is a trust dilemma, not a PD.

## 9. Martin and Kelly (2026)
- A Game-Theory Basis for U.S.-China Cooperation on AI Governance (Part I). Craig Martin, Michael J. Kelly. Just Security, 17 Nov 2026. https://www.justsecurity.org/164387/game-theory-basis-us-china-cooperation-ai/ . Policy commentary. Argues stag hunt given loss-of-control risk, conditional on verification.

## 10. Fernández Domingos and Han (2026)
- Falling Behind Drives Unsafe Development in an Idealised AI Race Experiment. Elias Fernández Domingos, The Anh Han. arXiv:2607.26034 (28 Jul 2026). Preprint (pre-registered experiment).
- Findings: uncertain time horizon; pre-registered risk-level comparison not supported; Unsafe play tracked strategic state — more Unsafe after opponent did, less when ahead, more when behind. Relevance: behavioural support for position-dependent incentives; not a test of diffusion rates.

## 11. Ho et al. (2024)
- Algorithmic progress in language models. Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl Guo, David Atkinson, Neil Thompson, Jaime Sevilla. NeurIPS 2024 (Advances in NeurIPS 37), doi:10.52202/079017-1856; arXiv:2403.05812.
- Findings: compute to reach fixed performance halves ~every 8 months (NeurIPS version: 90% CI ~2–22 months; arXiv v1 reported 95% CI ~5–14 months — **the two versions differ; cite the NeurIPS figure**); compute scaling contributed more than algorithms (Epoch summary: algorithms roughly half as much as compute).

## 12. Armstrong, Bostrom, Shulman (2016)
- Racing to the precipice: a model of artificial intelligence development. *AI & Society* 31(2): 201–206 (online 2015). https://doi.org/10.1007/s00146-015-0590-y. Peer reviewed.
- Findings: more teams and enmity raise disaster risk; more information about capabilities can increase danger.

## 13. Cave and Ó hÉigeartaigh (2018)
- An AI Race for Strategic Advantage: Rhetoric and Risks. Proc. AIES '18, pp. 36–40. https://doi.org/10.1145/3278721.3278780. Peer-reviewed conference paper (best paper).

## 14. Christiano (2018)
- Takeoff speeds. Paul Christiano. *The Sideways View* blog, 24 Feb 2018. https://sideways-view.com/2018/02/24/takeoff-speeds/ . Essay. Slow takeoff = continuous, economy-wide acceleration.

## 15. Hanson
- Economic Growth Given Machine Intelligence. Robin Hanson. Working paper (circa 1998–2001; PDF undated, affiliation UC Berkeley). https://mason.gmu.edu/~rhanson/aigrow.pdf . Not peer reviewed. Cite as undated working paper.

## 16. Autor (2015)
- Why Are There Still So Many Jobs? The History and Future of Workplace Automation. *Journal of Economic Perspectives* 29(3): 3–30. https://doi.org/10.1257/jep.29.3.3

## 17. Han, Pereira, Santos, Lenaerts (2019/2020)
- To regulate or not: a social dynamics analysis of the race for AI supremacy. arXiv:1907.12393 (v1 Jul 2019, v2 Jan 2020). Finding: race time-scale decides whether regulation is needed; in long races some risk-taking can improve welfare.

## 18–19. Epoch AI open/closed gap
- Emberson, L. "Open-weight models lag state-of-the-art by around 3 months on average", Epoch AI Data Insight, 30 Oct 2025 (ECI, ~7 points). CSV: https://epoch.ai/data/charts/open-weights-vs-closed-weights-models/benchmarked_models.csv
- Edwards, J., Emberson, L. "Open models lag state-of-the-art closed models by 4 months", Epoch AI, 29 May 2026 (since Jan 2026, ~8 ECI points).
- Our E13 uses the official 2025 CSV, downloaded 2 Dec 2026 (427 rows, 136 with ECI; checksum in data/sources.json).

## 20–22. RAND perspectives
- Frelinger, D. R., Mueller, K. P. *The AGI Rideout Strategy...* RAND PE-A4347-1, 27 Apr 2026. Not a strategy for winning the race; targets expectations of an overwhelming, enduring first-mover advantage.
- Root, P. *Equilibrium Strategies on the Path to Artificial General Intelligence*. RAND PE-A4788-1, 1 Jun 2026. Full text read: one-shot game has mutual sabotage dominant; the repeated model is a FINITE n-stage game in which advantage ACCUMULATES and raises the chance of a decisive wonder weapon; cooperation not sustainable in Games 3–4; only large accumulated catastrophic risk (Game 5) makes restraint attractive, offered as a hint, not a proof. **Correction:** an earlier draft cited Root as supporting trigger-strategy cooperation; it is now cited as the opposing result (finite horizon + accumulating advantage).
- Brands, H. *Don't Sweat the AGI Race: Why Concerns About Catastrophic Instability Are Overblown*. RAND PE-A4188-1, Sept 2025 (PDF also hosted by AEI). **Resolves the reviewer's doubt: it is a RAND publication by Hal Brands.**

## 23. Biais, Landier, Vives (2026)
- The Simple Game Theory of AI Races. HEC/IESE, 6 Nov 2026 (paper hosted on Vives's IESE site; working-paper status not stated). Rush/slow game: PD, multiple Pareto-ranked equilibria or chicken; negative externalities; fines vs monitoring as substitutes; between countries, embedded observers help or hinder depending on lag costs vs lead benefits (e.g. distillation).

## 24. Althoff et al. (2026)
- The Economics of Recursive Self-Improvement. Lukas Althoff, Basil Halperin, Brian Jabarian, Andrew Koh, Arjun Ramani, Philip Trammell, Parker Whitfill, Cheryl Wu. Working paper, 13 Jul 2026 (Stanford Digital Economy Lab listing). Net acceleration depends on the product of elasticities around feedback loops; back-of-envelope calibration: current loops not yet self-sustaining but strengthening; narrow R&D gains ≠ broad economic capability.

## 25–27. Verification and compute governance
- Baker, Kulp, Marks, Brundage, Heim. arXiv:2507.15916 (Jul 2025). Six largely independent verification layers; many technologies not yet built.
- Al Ramiah et al. arXiv:2506.20530 (Jun 2025). "Compute pause button" Governance–Enforcement–Verification framework.
- Harack, Trager, et al. *Verification for International AI Governance*. Oxford Martin AI Governance Initiative, 3 Jul 2025. Verification of many agreements appears feasible without speculative technology.

## 28. METR (2026)
- Kinniment et al. "AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure", METR blog, 20 Nov 2026. 50% time horizon doubling ~3.6 months (95% CI 2.1–4.9); verifiable TH2 subset 1.65 months (wide CI); METR Capability Index shows no strong acceleration across public frontier models. **Relevance: the strongest available public evidence bearing on premise 2, and it is mixed.**

## 29. Chen, Wang, Qu (2026)
- Recursive Self-Improvement in AI: From Bounded Self-Refinement to Autonomous Research Loops. arXiv:2607.07663. Survey of 1,250 papers; bounded self-refinement deployed; open-ended RSI limited by grounding, collapse and compute; improvement tracks verifiability of the signal.

## Excluded / unresolved
- **X1** "International AI Governance Under Incomplete Information": no publication with this title found by search; the claims attributed to it are not used. The concept (verification under uncertainty) is covered by #25 and #27 and by E06.
- **X2, X3**: DOI links present in the seed conversation that could not be resolved to a document. Not cited.
- RAND "AGI Rideout" was verified (#20) but only at abstract level; we cite it only for its stated scope.
- Standard theory (repeated games, public goods, network consensus, HHI) is cited as textbook background, not as new evidence.

## Corrections made after independent review
- Root (2026) reclassified from supporting to opposing (see #21).
- Fernández Domingos & Han: the ahead/behind effect is exploratory; the pre-registered hypothesis was not supported.
- E13 now uses Epoch's official CSV (sha256 in data/sources.json); the web-transcribed extract and the invalid bootstrap interval were withdrawn.
- Added precedents: Aghion et al. (2001), Green & Porter (1984); Han et al. (2019) now cited in the article.

## Corrections to the seed conversation
1. "Don't Sweat the AGI Race" is RAND (Hal Brands), not unknown/AEI.
2. Ho et al. CI differs between arXiv v1 and NeurIPS; NeurIPS used.
3. The 866 figure is the undiscounted infinite-horizon value, not a 36-month value.
4. RAND already contains a repeated-game analysis; novelty claims adjusted accordingly.
5. Davidson et al.'s equations were not verified; no theorem attributed.
6. Epoch's 4-month figure (2026) is a lag, not a half-life; our extract (to Sep 2025) cannot reproduce the 2026 figure.
