# Review D: Editorial review

**Manuscript:** "Beyond AGI: Technological Competition in a Post-Singularity World"
**Reviewer role:** independent editor (not the author)

## Verdict

**Minor-to-moderate revision. Do not publish as is.** The core argument is clear and well built: replace RAND's terminal prize with a stream of advantage that diffuses and compounds, and show that one rate difference decides between prisoner's dilemma and stag hunt. Three problems block publication. Notes about the drafting process are still in the text. The conclusion and implications claim results the experiments do not deliver. Premise 2, the provocative half of the title, is stated and then hedged until it does no work.

## Major findings

**M1. Drafting and review notes left in the published text.** §6 "(An earlier draft of this work quoted 866...)"; §7 "The first draft of this argument presented..."; §8 "including in reviews of earlier drafts of this paper" and "An earlier draft used the spectral radius"; §10 "which a hostile reviewer rightly asked for"; §3 "whose equations I could not access"; §10 "The direct download was blocked in the build environment". Readers never saw those drafts; these notes read as defensive.
*Rewrite:* delete the parentheticals in §6 and §8. §7 should open: "It is tempting to read 'the dilemma becomes continuous' as bad news. Standard game theory often says the opposite." §8 should open: "Discussions of AI leadership routinely treat three quantities as one." §10: "This gives the framework a prediction that separates it from the terminal-race view." Move the data-access caveats to the Reproducibility section or a footnote.

**M2. The conclusion and implications overclaim.** §14 says "In every scenario modelled, institutional responsiveness changed outcomes more than the shape of the technology curve." §15 says "the largest welfare effects come from how fast institutions adapt." No experiment compares those two levers on a common welfare measure. E12 varies institutions on unmeasured indices ("only the ordering is meaningful"), and E09 welfare is about externalities. §15 also says the incentive "depends on the ratio of exclusive compounding to diffusion", but the model depends on the *difference* \(\lambda+r-\gamma\). Only the tipping result (\(\gamma>2d\)) is ratio-like.
*Rewrite §14 (fourth implication):* "In the adaptation model, faster institutional response cut the peak gap by more than half, more than AI assistance under resource limits did. Institutional speed is a lever at least as important as the technology curve." *Rewrite §15:* "...the incentive to race depends on whether exclusive compounding outruns diffusion..." Then drop the welfare superlative.

**M3. Premise 2 is preserved in name but neutralised in substance.** The title promises a "post-singularity world". Yet §2 says "Most of what follows needs only premise 1", §3 ends "Premise 2 is therefore a scenario, and I treat it as one", and §13 says the evidence "already point[s] some way in that direction" (against it). Nowhere does the author make the *strongest case for* premise 2. The premise needs an advocate as well as a defence, and the separation of assumption from result is already good enough to support one.
*Fix:* add one paragraph to §3 after the METR/Althoff sentence. Make the affirmative case in the author's voice: which sub-network (for example code generation, evaluation and kernel optimisation) plausibly shows \(\phi>0\) now, and why aggregate indices would hide it. End that paragraph with "That is my wager; the rest of this article does not depend on winning it." The position then stays provocative while remaining honestly labelled.

**M4. The conclusion's closing triad does not land.** "may be a race without a destination... may be a transition without a starting gun... may not be creating intelligence" reads like generic AI-generated prose. Its last clause also introduces a new idea ("access to intelligence is no longer scarce") that the article never argues; the article is about *exclusivity* of advantage. Keep the second sentence, which is good, and tie the ending to the actual result: "The singularity may be a transition without a starting gun. If so, the question that matters is not who arrives first, but how long any lead stays exclusive, and whether our institutions can move as fast as it erodes."

**M5. Unverified empirical figure.** Figure 11 rests on a "transcribed extract... not checked against the official file". This is the article's only empirical exhibit. Verify it against Epoch's release before publishing, or cut the 7.1-month headline and present it only as a measurement-dependence illustration.

## Minor findings

- **Experiment count.** The text says "Fourteen experiments", but there are 13 notebooks and E03 is never cited. Reconcile these.
- **Notation collisions.** \(T\) is the temptation payoff (§4) and also transformation (§12). \(d\) is diffusion (§8) and also detection probability (§7). \(\beta\) is used as \(\beta_{ij}\) and again in \(\beta I_S\). \(\gamma\) changes meaning in the §8 tipping model. Rename the §12 and §8 symbols.
- **Mathematical accessibility.** §4–§7 suit a technical general reader. Two passages do not: the Kronecker/spectral-abscissa paragraph at the end of §8, and "spectral radius of the exponent matrix" in §3, which is undefined. Cut the §8 paragraph to a single sentence plus a notebook link. In §3, gloss the term as "roughly, whether feedback around the network's loops amplifies more than it decays".
- **Section order.** §9 (literature) comes after the model and interrupts the path from model to experiments. Move a condensed §9 to sit after §3, or trim the table to rows that drop something.
- **Caveat density.** Hedging is mostly well calibrated. The open/closed lag is caveated three times (§9, §10 twice), and "Illustrative" ends 9 of 13 captions. Say once, in §10, that all simulation figures are illustrative, then drop the tag from captions where the parameters are already named.
- **Figures.** Selection is good: F01, F09, F04 and F17 carry the argument.
  - F09 (Figure 6): the colour scale is nearly saturated in dark blue across most of the plane, so it is hard to read. The footer also says "Same parameters as F08", but F08 is not in the article. Clip the colour scale to 0.5–1.0 and remove the internal reference.
  - F17 shows B1's peak adaptation gap at 119, which the text never mentions. It is the most striking number in the figure, so mention it.
  - §10 says B3 "tips", but F17 shows B3 at 0.07 and HHI 0.50, so B3 did not tip at base parameters. Say so.
  - The thumbnail is F09, a dark heatmap that will look poor in a feed. Use F01.

## Scores

**Clarity and readability: 78/100.** The argument structure is strong. Section titles mostly say what the section shows, the worked numbers check out (for example the half-lives, \(p^*=2/3\), and the 28-month doubling), and paragraphs are substantive rather than choppy. Points are lost for the leftover drafting notes, the notation collisions, two passages of mathematics beyond the target reader, and the literature section interrupting the main line.

**Publication readiness: 33/50.** Reproducibility, citations and assumption/result separation are above blog norms. Readiness is held back by the drafting notes (M1), the unsupported closing claims (M2), the unverified empirical figure (M5), the experiment-count mismatch, and a conclusion that ends on a theme the article never develops. Each fix is small, so a single focused pass should bring this to roughly 43–45.
