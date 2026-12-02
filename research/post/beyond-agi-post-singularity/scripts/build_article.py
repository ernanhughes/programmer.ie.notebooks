"""Render publication/manuscript.src.md into the Hugo article: numbered citations with stable anchors,
reference list with canonical links and back-links, and the notebook table."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_notebooks import NOTEBOOKS, REPO, NB_DIR  # noqa: E402

REFS = {
    "abraham2025rand": "Lisa Abraham, Joshua Kavner and Alvin Moon, [A Prisoner's Dilemma in the Race to Artificial General Intelligence](https://doi.org/10.7249/RRA4245-1), RAND Corporation, RR-A4245-1, December 2025.",
    "drexler2019cais": "K. Eric Drexler, [Reframing Superintelligence: Comprehensive AI Services as General Intelligence](https://ora.ox.ac.uk/objects/uuid:9c05427a-6390-4b42-9c55-ee45f73a26ad), Future of Humanity Institute, University of Oxford, technical report, 2019.",
    "vinge1993": "Vernor Vinge, [The Coming Technological Singularity: How to Survive in the Post-Human Era](https://ntrs.nasa.gov/citations/19940022856), *Vision-21* symposium, NASA Lewis Research Center, 1993.",
    "aghion2017ai": "Philippe Aghion, Benjamin F. Jones and Charles I. Jones, [Artificial Intelligence and Economic Growth](https://www.nber.org/papers/w23928), NBER Working Paper 23928, 2017; published in *The Economics of Artificial Intelligence: An Agenda*, 2019.",
    "davidson2026explosive": "Tom Davidson, Basil Halperin, Thomas Houlden and Anton Korinek, [When Does Automating AI Research Produce Explosive Growth? Feedback Loops in Innovation Networks](https://doi.org/10.3386/w35155), NBER Working Paper 35155, 2026.",
    "jones2026weaklinks": "Charles I. Jones and Christopher Tonetti, [Past Automation and Future AI: How Weak Links Tame the Growth Explosion](https://doi.org/10.3386/w36050), NBER Working Paper 36050, November 2026.",
    "srikanth2026rsi": "Dhruv Srikanth, Bingchen Zhao, Dixing Xu, Yuxiang Wu and Zhengyao Jiang, [Recursive self-improvement of AI research agents](https://arxiv.org/abs/2609.26457), arXiv:2609.26457, September 2026 (preprint).",
    "metr2026q4": "Megan Kinniment et al., [AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure](https://metr.org/blog/2026-11-20-q4-2026-capability-update/), METR, 20 November 2026.",
    "althoff2026rsi": "Lukas Althoff, Basil Halperin, Brian Jabarian, Andrew Koh, Arjun Ramani, Philip Trammell, Parker Whitfill and Cheryl Wu, [The Economics of Recursive Self-Improvement](https://digitaleconomy.stanford.edu/publication/the-economics-of-recursive-self-improvement/), working paper, July 2026.",
    "fudenberg1986folk": "Drew Fudenberg and Eric Maskin, The Folk Theorem in Repeated Games with Discounting or with Incomplete Information, [*Econometrica* 54(3), 533–554](https://www.jstor.org/stable/1911307), 1986.",
    "root2026equilibrium": "Philip Root, [Equilibrium Strategies on the Path to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4788-1.html), RAND Corporation, PE-A4788-1, June 2026.",
    "fernandezdomingos2026falling": "Elias Fernández Domingos and The Anh Han, [Falling Behind Drives Unsafe Development in an Idealised AI Race Experiment](https://arxiv.org/abs/2607.26034), arXiv:2607.26034, July 2026 (preprint).",
    "baker2025verifying": "Mauricio Baker, Gabriel Kulp, Oliver Marks, Miles Brundage and Lennart Heim, [Verifying International Agreements on AI: Six Layers of Verification for Rules on Large-Scale AI Development and Deployment](https://arxiv.org/abs/2507.15916), arXiv:2507.15916, 2025.",
    "harack2025verification": "Ben Harack, Robert F. Trager et al., [Verification for International AI Governance](https://www.oxfordmartin.ox.ac.uk/publications/verification-for-international-ai-governance), Oxford Martin AI Governance Initiative, July 2025.",
    "armstrong2016precipice": "Stuart Armstrong, Nick Bostrom and Carl Shulman, [Racing to the precipice: a model of artificial intelligence development](https://doi.org/10.1007/s00146-015-0590-y), *AI & Society* 31(2), 201–206, 2016.",
    "cave2018race": "Stephen Cave and Seán S. Ó hÉigeartaigh, [An AI Race for Strategic Advantage: Rhetoric and Risks](https://doi.org/10.1145/3278721.3278780), *Proceedings of AIES 2018*, 36–40.",
    "katzke2024manhattan": "Corin Katzke and Gideon Futerman, [The Manhattan Trap: Why a Race to Artificial Superintelligence is Self-Defeating](https://arxiv.org/abs/2501.14749), arXiv:2501.14749, January 2025 (preprint).",
    "martin2026justsecurity": "Craig Martin and Michael J. Kelly, [A Game-Theory Basis for U.S.-China Cooperation on AI Governance (Part I)](https://www.justsecurity.org/164387/game-theory-basis-us-china-cooperation-ai/), *Just Security*, 17 November 2026.",
    "biais2026simple": "Bruno Biais, Augustin Landier and Xavier Vives, [The Simple Game Theory of AI Races](https://blog.iese.edu/xvives/files/2026/11/AI-races.pdf), November 2026.",
    "frelinger2026rideout": "David R. Frelinger and Karl P. Mueller, [The AGI Rideout Strategy for Reducing Strategic Risk and Promoting Stability in the Transition to Artificial General Intelligence](https://www.rand.org/pubs/perspectives/PEA4347-1.html), RAND Corporation, PE-A4347-1, April 2026.",
    "christiano2018takeoff": "Paul Christiano, [Takeoff speeds](https://sideways-view.com/2018/02/24/takeoff-speeds/), *The Sideways View*, 24 February 2018.",
    "hanson_aigrow": "Robin Hanson, [Economic Growth Given Machine Intelligence](https://mason.gmu.edu/~rhanson/aigrow.pdf), working paper, undated.",
    "ho2024algorithmic": "Anson Ho, Tamay Besiroglu, Ege Erdil, David Owen, Robi Rahman, Zifan Carl Guo, David Atkinson, Neil Thompson and Jaime Sevilla, [Algorithmic progress in language models](https://doi.org/10.52202/079017-1856), *Advances in Neural Information Processing Systems 37* (NeurIPS 2024).",
    "emberson2025open": "Luke Emberson, [Open-weight models lag state-of-the-art by around 3 months on average](https://epoch.ai/data-insights/open-weights-vs-closed-weights-models), Epoch AI, October 2025.",
    "edwards2026open": "Jack Edwards and Luke Emberson, [Open models lag state-of-the-art closed models by 4 months](https://epoch.ai/data-insights/open-closed-eci-gap), Epoch AI, May 2026.",
    "alramiah2025compute": "Ananthi Al Ramiah, Raymond Koopmanschap, Josh Thorsteinson, Sadruddin Khan, Jim Zhou, Shafira Noh, Joep Meindertsma and Farhan Shafiq, [Toward a Global Regime for Compute Governance: Building the Pause Button](https://arxiv.org/abs/2506.20530), arXiv:2506.20530, 2025.",
    "autor2015jobs": "David H. Autor, [Why Are There Still So Many Jobs? The History and Future of Workplace Automation](https://doi.org/10.1257/jep.29.3.3), *Journal of Economic Perspectives* 29(3), 3–30, 2015.",
    "aghion2001competition": "Philippe Aghion, Christopher Harris, Peter Howitt and John Vickers, Competition, Imitation and Growth with Step-by-Step Innovation, [*Review of Economic Studies* 68(3), 467–492](https://econpapers.repec.org/RePEc:oup:restud:v:68:y:2001:i:3:p:467-492.), 2001.",
    "green1984noncooperative": "Edward J. Green and Robert H. Porter, Noncooperative Collusion under Imperfect Price Information, [*Econometrica* 52(1), 87–100](https://www.jstor.org/stable/1911462), 1984.",
    "han2019regulate": "The Anh Han, Luís Moniz Pereira, Francisco C. Santos and Tom Lenaerts, [To regulate or not: a social dynamics analysis of the race for AI supremacy](https://arxiv.org/abs/1907.12393), arXiv:1907.12393, 2019.",
    "brands2025sweat": "Hal Brands, [Don't Sweat the AGI Race: Why Concerns About Catastrophic Instability Are Overblown](https://www.rand.org/pubs/perspectives/PEA4188-1.html), RAND Corporation, PE-A4188-1, September 2025.",
    "chollet2019measure": "François Chollet, [On the Measure of Intelligence](https://arxiv.org/abs/1911.01547), arXiv:1911.01547, 2019.",
    "legg2007universal": "Shane Legg and Marcus Hutter, [Universal Intelligence: A Definition of Machine Intelligence](https://doi.org/10.1007/s11023-007-9079-x), *Minds and Machines* 17(4), 391–444, 2007.",
    "amdahl1967validity": "Gene M. Amdahl, [Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities](https://doi.org/10.1145/1465482.1465560), *Proceedings of the AFIPS Spring Joint Computer Conference*, 483–485, 1967.",
    "brown2024monkeys": "Bradley Brown, Jordan Juravsky, Ryan Ehrlich, Ronald Clark, Quoc V. Le, Christopher Ré and Azalia Mirhoseini, [Large Language Monkeys: Scaling Inference Compute with Repeated Sampling](https://arxiv.org/abs/2407.21787), arXiv:2407.21787, 2024.",
    "kim2025correlated": "Elliot Myunghoon Kim, Avi Garg, Kenny Peng and Nikhil Garg, [Correlated Errors in Large Language Models](https://proceedings.mlr.press/v267/kim25e.html), *Proceedings of the 42nd International Conference on Machine Learning*, PMLR 267, 30038–30066, 2025.",
    "deepseek2024v3": "DeepSeek-AI, [DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437), arXiv:2412.19437, December 2024.",
    "novikov2025alphaevolve": "Alexander Novikov et al., [AlphaEvolve: A coding agent for scientific and algorithmic discovery](https://arxiv.org/abs/2506.13131), arXiv:2506.13131, 2025 (white paper; announced by Google DeepMind on 14 May 2025).",
    "omohundro2008drives": "Stephen M. Omohundro, [The Basic AI Drives](https://selfawaresystems.com/2007/11/30/paper-on-the-basic-ai-drives/), in P. Wang, B. Goertzel and S. Franklin (eds), *Artificial General Intelligence 2008: Proceedings of the First AGI Conference*, IOS Press, 483–492, 2008.",
    "lecun2022path": "Yann LeCun, [A Path Towards Autonomous Machine Intelligence](https://openreview.net/forum?id=BZ5a1r-kVsf), version 0.9.2, 27 June 2022.",
    "assran2023ijepa": "Mahmoud Assran et al., [Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture](https://arxiv.org/abs/2301.08243), *CVPR 2023* (I-JEPA).",
    "bardes2024vjepa": "Adrien Bardes et al., [Revisiting Feature Prediction for Learning Visual Representations from Video](https://arxiv.org/abs/2404.08471), arXiv:2404.08471, 2024 (V-JEPA).",
    "assran2025vjepa2": "Mahmoud Assran et al., [V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning](https://arxiv.org/abs/2506.09985), arXiv:2506.09985, June 2025.",
    "finn2017maml": "Chelsea Finn, Pieter Abbeel and Sergey Levine, [Model-Agnostic Meta-Learning for Fast Adaptation of Deep Networks](https://arxiv.org/abs/1703.03400), *ICML 2017*.",
    "ellis2021dreamcoder": "Kevin Ellis et al., [DreamCoder: Bootstrapping Inductive Program Synthesis with Wake-Sleep Library Learning](https://doi.org/10.1145/3453483.3454080), *PLDI 2021*.",
    "wang2019poet": "Rui Wang, Joel Lehman, Jeff Clune and Kenneth O. Stanley, [Paired Open-Ended Trailblazer (POET): Endlessly Generating Increasingly Complex and Diverse Learning Environments and Their Solutions](https://arxiv.org/abs/1901.01753), arXiv:1901.01753, 2019.",
    "lehman2011novelty": "Joel Lehman and Kenneth O. Stanley, [Abandoning Objectives: Evolution Through the Search for Novelty Alone](https://doi.org/10.1162/EVCO_a_00025), *Evolutionary Computation* 19(2), 189–223, 2011.",
    "arjovsky2019irm": "Martin Arjovsky, Léon Bottou, Ishaan Gulrajani and David Lopez-Paz, [Invariant Risk Minimization](https://arxiv.org/abs/1907.02893), arXiv:1907.02893, 2019.",
    "scholkopf2021causal": "Bernhard Schölkopf, Francesco Locatello, Stefan Bauer, Nan Rosemary Ke, Nal Kalchbrenner, Anirudh Goyal and Yoshua Bengio, [Toward Causal Representation Learning](https://doi.org/10.1109/JPROC.2021.3058954), *Proceedings of the IEEE* 109(5), 612–634, 2021.",
    "kirkpatrick2017ewc": "James Kirkpatrick et al., [Overcoming catastrophic forgetting in neural networks](https://doi.org/10.1073/pnas.1611835114), *Proceedings of the National Academy of Sciences* 114(13), 3521–3526, 2017.",
    "hutter2005universal": "Marcus Hutter, [*Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*](https://doi.org/10.1007/b138233), Springer, 2005.",
    "schmidhuber2007godel": "Jürgen Schmidhuber, [Gödel Machines: Fully Self-Referential Optimal Universal Self-Improvers](https://arxiv.org/abs/cs/0309048), in B. Goertzel and C. Pennachin (eds), *Artificial General Intelligence*, Springer, 2007 (first circulated 2003).",
    "wolpert1997nfl": "David H. Wolpert and William G. Macready, [No Free Lunch Theorems for Optimization](https://doi.org/10.1109/4235.585893), *IEEE Transactions on Evolutionary Computation* 1(1), 67–82, 1997.",
    "lake2017building": "Brenden M. Lake, Tomer D. Ullman, Joshua B. Tenenbaum and Samuel J. Gershman, [Building machines that learn and think like people](https://doi.org/10.1017/S0140525X16001837), *Behavioral and Brain Sciences* 40, e253, 2017.",
    "yang2025outlier": "Bo Yang, [Self-Replicating Hierarchical Structures Emerge in a Binary Cellular Automaton](https://arxiv.org/abs/2305.19504), arXiv:2305.19504, May 2023; journal version published in *Artificial Life* 31(1), 2025.",
    "hintze2025selfreplication": "Arend Hintze and Clifford Bohm, [Rethinking Self-Replication: Detecting Distributed Selfhood in the Outlier Cellular Automaton](https://arxiv.org/abs/2508.08047), arXiv:2508.08047, August 2025.",
}


def build(src: Path, out: Path):
    text = src.read_text()
    order = []
    seen_anchor = set()

    def repl(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        parts = []
        for k in keys:
            if k not in REFS:
                raise KeyError(f"unknown citation key {k}")
            if k not in order:
                order.append(k)
            n = order.index(k) + 1
            anchor = "" if n in seen_anchor else f'<a id="cite-{n}"></a>'
            seen_anchor.add(n)
            parts.append(f"{anchor}[[{n}]](#ref-{n})")
        return " ".join(parts)

    text = re.sub(r"\[(@[^\]]+)\]", repl, text)
    # figure numbers by order of first image appearance: {{fig:F07}} -> 8
    figs = []
    for f in re.findall(r"/img/post-singularity/(F\d+)\.svg", text):
        if f not in figs:
            figs.append(f)
    def fig(m):
        if m.group(1) not in figs:
            raise KeyError(f"figure {m.group(1)} referenced but not shown")
        return str(figs.index(m.group(1)) + 1)
    text = re.sub(r"\{\{fig:(F\d+)\}\}", fig, text)
    refs = "\n\n".join(f'<a id="ref-{i}"></a>\n**[{i}]** {REFS[k]} [↩](#cite-{i})' for i, k in enumerate(order, 1))
    rows = "\n".join(
        f"| {nb[4]} | [{nb[0]}.ipynb](https://github.com/{REPO}/blob/main/{NB_DIR}/{nb[0]}.ipynb) | "
        f"[Open in Colab](https://colab.research.google.com/github/{REPO}/blob/main/{NB_DIR}/{nb[0]}.ipynb) |"
        for nb in NOTEBOOKS)
    text = text.replace("{{REFERENCES}}", refs).replace("{{NOTEBOOK_ROWS}}", rows)
    unused = sorted(set(REFS) - set(order))
    out.write_text(text)
    print(f"{len(order)} references cited; unused keys: {unused}")


if __name__ == "__main__":
    build(ROOT / "publication" / "manuscript.src.md", ROOT / "publication" / "manuscript.md")
