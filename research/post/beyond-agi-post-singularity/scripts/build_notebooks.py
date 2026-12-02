"""Build self-contained, Colab-ready public notebooks (no private modules).

Each notebook embeds the exact model source, the experiment script and the figure code, writes
them into a scratch folder at run time, executes the experiment and shows the results. Nothing
is downloaded except the pip-installable scientific stack.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import nbformat as nbf

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "notebooks"
OUT.mkdir(exist_ok=True)
REPO = "ernanhughes/programmer.ie.notebooks"
NB_DIR = "notebooks/post-singularity"

REFS = {
    "rand": "Abraham, Kavner and Moon (2025), *A Prisoner's Dilemma in the Race to Artificial General Intelligence*, RAND RR-A4245-1, https://doi.org/10.7249/RRA4245-1",
    "folk": "Fudenberg and Maskin (1986), The folk theorem in repeated games with discounting or with incomplete information, *Econometrica* 54(3).",
    "epoch": "Edwards and Emberson (2026), *Open models lag state-of-the-art closed models by 4 months*, Epoch AI, https://epoch.ai/data-insights/open-closed-eci-gap ; Emberson (2025), *Open-weight models lag state-of-the-art by around 3 months on average*, https://epoch.ai/data-insights/open-weights-vs-closed-weights-models",
    "davidson": "Davidson, Halperin, Houlden and Korinek (2026), *When Does Automating AI Research Produce Explosive Growth?*, NBER w35155, https://www.nber.org/papers/w35155",
    "jones": "Jones and Tonetti (2026), *Past Automation and Future AI: How Weak Links Tame the Growth Explosion*, NBER w36050, https://www.nber.org/papers/w36050",
    "biais": "Biais, Landier and Vives (2026), *The Simple Game Theory of AI Races*, https://blog.iese.edu/xvives/files/2026/11/AI-races.pdf",
    "fdh": "Fernández Domingos and Han (2026), *Falling Behind Drives Unsafe Development in an Idealised AI Race Experiment*, arXiv:2607.26034",
    "baker": "Baker, Kulp, Marks, Brundage and Heim (2025), *Verifying International Agreements on AI*, arXiv:2507.15916",
    "autor": "Autor (2015), Why Are There Still So Many Jobs?, *Journal of Economic Perspectives* 29(3), https://doi.org/10.1257/jep.29.3.3",
}

NOTEBOOKS = [
    ("01-rand-baseline", "e01_rand_baseline", [], ["rand"],
     "Reproducing the RAND AGI-race game",
     r"""Abraham, Kavner and Moon model two countries choosing **Baseline** or **Accelerated** development. With first-mover value $A$, second-mover value $B$, the probability $x$ that a cautious country still arrives first against an accelerating rival, and a shared risk cost $c$ paid by *both* whenever either accelerates, the expected payoffs are

$$R=\tfrac12(A+B),\quad T=(1-x)A+xB-c,\quad S=xA+(1-x)B-c,\quad P=\tfrac12(A+B)-c.$$

Three identities hold exactly: $T-R=(0.5-x)(A-B)-c$, $R-P=c$ and $P-S=(0.5-x)(A-B)$. So whenever $c>0$, the single condition $(0.5-x)(A-B)>c$ already implies the full prisoner's-dilemma ordering $T>R>P>S$; when it fails (and $x<0.5$) the game is a **stag hunt**, which RAND calls a coordination game.""",
     "Within RAND's own structure the unilateral condition is sufficient for a prisoner's dilemma, because the shared cost links the four payoffs. That is not true of every extension: if mutual acceleration carries a larger risk than unilateral acceleration, the same condition can describe a game of chicken (see the test suite)."),
    ("02-continuous-payoffs", "e02_continuous_payoffs", ["f05", "f06"], ["rand"],
     "From a terminal prize to a stream of advantage",
     r"""Replace the one-off prize gap $A-B$ with an exclusive advantage *flow* $v(t)$ (utility per month) that diffuses at rate $\lambda$ and compounds at rate $\gamma$:

$$\frac{dv}{dt}=(\gamma-\lambda)v,\qquad F_H=\int_0^H v_0e^{(\gamma-\lambda-r)t}dt=v_0\frac{e^{kH}-1}{k},\quad k=\gamma-\lambda-r.$$

With an infinite horizon, $F=v_0/(\lambda+r-\gamma)$, valid only when $\gamma<\lambda+r$.""",
     "The 866 that appears in early drafts of this work is $100/\\lambda$: the undiscounted, infinite-horizon value. Over 36 months with 1% monthly discounting the value of the same advantage is about 788. Labels matter."),
    ("03-diffusion-and-compounding", "e02_continuous_payoffs", ["f07"], ["rand"],
     "When does unilateral acceleration pay?",
     r"""Substituting $F$ for $A-B$ gives the diffusion-adjusted RAND condition

$$(0.5-x)\frac{v_0}{\lambda+r-\gamma}>c.$$

Faster diffusion shrinks the incentive; exclusive compounding enlarges it, without limit as $\gamma\to\lambda+r$.""",
     "The phase boundary is a modelling result, not a measurement: it moves with $x$, $c$ and $v_0$, none of which is observed."),
    ("04-repeated-games", "e05_repeated_games", ["f08", "f09"], ["rand", "folk"],
     "Why removing the finish line can help cooperation",
     r"""In an indefinitely repeated game, grim trigger sustains restraint when $\delta\ge\delta^*=\frac{T-R}{T-P}$. In the diffusion-adjusted RAND game $T-R=(0.5-x)F-c$ and $R-P=c$, so

$$\delta^*=1-\frac{c}{(0.5-x)F},\qquad \frac{\partial\delta^*}{\partial\lambda}<0,\quad \frac{\partial\delta^*}{\partial\gamma}>0.$$

$F$ here is the present value of the stream *created in one decision round*. Because the advantage dynamics are linear, streams from different rounds superpose, so booking each stream to the round that created it involves no double counting; the notebook checks this against an explicit simulation.""",
     "The result is specific to this stage game and grim trigger with perfect monitoring. Saturating (nonlinear) compounding breaks the superposition argument; the state-dependence check shows the linear $F$ overstated the value of a lead by between about 1.2 and 4 times in the saturating cases tested (the factor depends on the cap)."),
    ("05-verification", "e06_verification", [], ["baker", "rand"],
     "Imperfect verification and false accusations",
     r"""With detection probability $d$ and false-alarm probability $f$ per round, grim trigger on public signals requires

$$\delta\ \ge\ \frac{q}{(d-f)\,p+q(1-f)},\qquad q=T-R,\ p=R-P.$$

The notebook also simulates how long cooperation survives false alarms under grim trigger and under a forgiving, finite punishment just long enough to deter.""",
     "Grim trigger is brittle: with a 3% false-alarm rate it loses most of its cooperation within 200 rounds. The shortest punishment that still deters (found from the exact value recursion, false alarms included) keeps most of it. Verification design matters as much as verification accuracy."),
    ("06-innovation-networks", "e07_innovation_networks", ["f02", "f03"], ["davidson"],
     "Superexponential growth without a general agent",
     r"""Single stock: $\dot K=\kappa K^{1+\phi}$, with $K(t)=[K_0^{-\phi}-\phi\kappa t]^{-1/\phi}$ and formal divergence at $t^*=K_0^{-\phi}/(\phi\kappa)$ when $\phi>0$.

Network (our own specification, not Davidson et al.'s model): $\dot K_i=b_iR_i\prod_jK_j^{\beta_{ij}}-\mu_iK_i$. In the symmetric case divergence occurs iff $\sum_j\beta_j>1$. For random heterogeneous networks we test whether divergence tracks the spectral radius $\rho(\beta)>1$.""",
     "The spectral-radius pattern is a numerical regularity for this specification (with $\\mu=0$), measured as a threshold crossing and re-checked with a longer horizon; it is not a theorem, and it is not a reproduction of Davidson et al., whose equations we did not have."),
    ("07-technological-concentration", "e08_concentration", ["f10", "f11", "f12"], [],
     "Growth is not concentration",
     r"""Shares $p_i=L_i/\sum_jL_j$, concentration $\mathcal H=\sum_ip_i^2$, and the exact identity

$$\dot{\mathcal H}=\frac{2}{Q}\sum_i(p_i-\mathcal H)\dot L_i.$$

Two participants: $\dot p=(g_1-g_2)p(1-p)+d(1-2p)$ with stable equilibrium $p^*=\frac{(\Delta-2d)+\sqrt{\Delta^2+4d^2}}{2\Delta}<1$ for any $d>0$.""",
     "Linear diffusion caps relative concentration even while absolute gaps grow without bound. Whether that is reassuring depends on whether absolute or relative capability confers power, which the model cannot decide."),
    ("08-externalities", "e09_externalities", ["f15"], ["biais", "autor"],
     "Captured benefits, shared harms",
     r"""Each actor chooses an acceleration intensity $a_k$. Private payoff: $b_ka_k-\tfrac12\kappa a_k^2-\theta_k(h_ka_k+s_k\Lambda P(a))$; social welfare counts all harms. $P(a)=1-e^{-\eta\sum a}$ is a shared catastrophe probability.""",
     "All parameters are illustrative. The robust point is structural: internalising one's own harms does not close the gap while catastrophe risk is a commons."),
    ("09-resource-constraints", "e10_constraints", ["f13"], ["jones"],
     "Bottlenecks and finite-time divergence",
     r"""The same superexponential core ($\phi=0.3$) under saturation, rising research difficulty, depreciation, capped feedback (compute and energy) and experimental delay.""",
     "Delays and depreciation only postpone the formal divergence; saturation, rising difficulty and capped feedback remove it. Whichever constraint binds first in reality is an empirical question."),
    ("10-governance", "e11_governance", [], ["baker", "biais"],
     "Which levers make restraint self-enforcing?",
     r"""Starting from a baseline in which restraint is not sustainable under imperfect monitoring, each mechanism moves one lever: verification ($d\uparrow,f\downarrow$), liability (private cost $\uparrow$), compute caps ($\gamma\downarrow$), diffusion mandates ($\lambda\uparrow$), benefit sharing, and more frequent decision rounds.""",
     "Comparative statics on illustrative parameters, not a policy evaluation. Mandated diffusion can also spread dangerous capabilities; the model does not price that."),
    ("11-societal-adaptation", "e12_adaptation", ["f16"], ["autor"],
     "The adaptation gap",
     r"""$G(t)=T(t)-S(t)$, with $\dot S=\eta[T-S]_++\beta I_S$. $T$ and $S$ are conceptual indices, not measurements.""",
     "The ordering of scenarios is robust; the magnitudes are not interpretable without measured indices."),
    ("12-empirical-diffusion", "e13_empirical_diffusion", ["f14"], ["epoch"],
     "How far behind are open models?",
     r"""Open and closed frontiers $O(t)$, $C(t)$ on the Epoch Capabilities Index and the horizontal lag $\text{lag}(t)=t-\min\{s:C(s)\ge O(t)\}$. A lag is not a diffusion half-life: a constant four-month lag and an exponential with a four-month half-life imply different present values.""",
     "The data are Epoch AI's official file (models to September 2025; checksum in data/sources.json). The lag is descriptive: it depends on the window and on what counts as open, and it is not a diffusion half-life."),
    ("13-comparative-framework", "e14_comparative_framework", ["f04", "f17"], ["rand"],
     "Terminal race or continuous competition?",
     r"""B1 terminal race, B2 continuous competition, B3 recursive ecosystem ($g_i=g+\gamma(2p_i-1)$), B4 constrained recursive ecosystem, all with shared parameters. In B3 the symmetric outcome loses stability exactly when $\gamma>2d$.""",
     "The frameworks predict different gap dynamics near a threshold. That prediction is testable; this notebook only shows the signatures."),
]


def embed_files():
    files = {}
    for p in sorted((ROOT / "src" / "post_singularity").glob("*.py")):
        files[f"src/post_singularity/{p.name}"] = p.read_text()
    for p in sorted((ROOT / "experiments").glob("*.py")):
        files[f"experiments/{p.name}"] = p.read_text()
    files["scripts/generate_figures.py"] = (ROOT / "scripts" / "generate_figures.py").read_text()
    files["data/raw/epoch_benchmarked_models.csv"] = (ROOT / "data" / "raw" / "epoch_benchmarked_models.csv").read_text()
    return files


def build():
    files = embed_files()
    setup = ("# Self-contained setup: writes the exact model, experiment and figure code into ./ps_work\n"
             "import json, os, sys, importlib.util, pathlib\n"
             "try:\n    import numpy, scipy, pandas, matplotlib\nexcept ImportError:\n"
             "    import subprocess; subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'numpy', 'scipy', 'pandas', 'matplotlib'], check=True)\n"
             f"FILES = json.loads({json.dumps(json.dumps(files))})\n"
             "WORK = pathlib.Path('ps_work').resolve()\n"
             "for rel, txt in FILES.items():\n    p = WORK / rel; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(txt)\n"
             "sys.path[:0] = [str(WORK / 'src'), str(WORK / 'experiments')]\n"
             "def load(path, name):\n    spec = importlib.util.spec_from_file_location(name, WORK / path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m\n"
             "print('model files written to', WORK)")
    for slug, exp, figs, refs, title, model_md, interp in NOTEBOOKS:
        nb = nbf.v4.new_notebook()
        colab = f"https://colab.research.google.com/github/{REPO}/blob/main/{NB_DIR}/{slug}.ipynb"
        cells = [
            nbf.v4.new_markdown_cell(
                f"# {title}\n\n*POST-SINGULARITY-01 companion notebook for* **Beyond AGI: Technological Competition in a Post-Singularity World** "
                f"(Ernan Hughes, Programmer.ie).\n\n[Open in Colab]({colab})\n\n"
                f"**Experiment:** `{exp}`. Results here are produced by running the same code as the article's research package."),
            nbf.v4.new_markdown_cell("## The model\n\n" + model_md),
            nbf.v4.new_code_cell(setup),
            nbf.v4.new_markdown_cell("## Parameters\n\nThe configuration used for the article. Edit and re-run to explore."),
            nbf.v4.new_code_cell(f"exp = load('experiments/{exp}.py', '{exp}')\nprint(json.dumps(exp.CONFIG if hasattr(exp, 'CONFIG') else {{}}, indent=1, default=str)[:3000])"),
            nbf.v4.new_markdown_cell("## Run the experiment"),
            nbf.v4.new_code_cell("_ = exp.run()\nfor p in sorted((WORK / 'results').glob('*/*.json')):\n    d = json.loads(p.read_text())\n    print(p.relative_to(WORK), '|', d['evidence_type'])"),
            nbf.v4.new_code_cell(_summary_code(exp)),
        ]
        if figs:
            cells.append(nbf.v4.new_markdown_cell("## Figures"))
            cells.append(nbf.v4.new_code_cell(
                "from IPython.display import SVG, display\ngf = load('scripts/generate_figures.py', 'generate_figures')\n"
                + "".join(f"gf.{f}(); display(SVG(filename=str(WORK / 'figures' / 'svg' / '{f.upper()}.svg')))\n" for f in figs)))
        cells.append(nbf.v4.new_markdown_cell("## Interpretation and limitations\n\n" + interp))
        cells.append(nbf.v4.new_markdown_cell("## References\n\n" + ("\n".join(f"- {REFS[r]}" for r in refs) if refs else "- See the article's reference list.")))
        nb["cells"] = cells
        nb["metadata"]["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
        nbf.write(nb, OUT / f"{slug}.ipynb")
    readme = ["# Post-singularity notebooks", "", "Companion notebooks for *Beyond AGI: Technological Competition in a Post-Singularity World* (POST-SINGULARITY-01).",
              "Each notebook is self-contained: it embeds the exact model and experiment code and needs only numpy, scipy, pandas and matplotlib.", "",
              "| Notebook | Colab |", "| --- | --- |"]
    for slug, *_rest in NOTEBOOKS:
        title = _rest[3]
        readme.append(f"| [{title}]({slug}.ipynb) | [Open](https://colab.research.google.com/github/{REPO}/blob/main/{NB_DIR}/{slug}.ipynb) |")
    (OUT / "README.md").write_text("\n".join(readme) + "\n")
    print("built", len(NOTEBOOKS), "notebooks")


def _summary_code(exp):
    snippets = {
        "e01_rand_baseline": "r = json.loads((WORK/'results/e01/classification.json').read_text())['results']\nprint(json.dumps(r['worked_examples'], indent=1)); print('PD iff margin>0 mismatches:', r['pd_iff_margin_mismatches'], 'of', r['pd_iff_margin_checked'])\nimport matplotlib.pyplot as plt, numpy as np\nm = r['maps']['1.0']; cls = sorted({c for row in m for c in row}); idx = np.array([[cls.index(c) for c in row] for row in m])\nplt.figure(figsize=(6,4)); plt.pcolormesh(r['x'], r['gap'], idx, shading='auto', cmap='Blues'); plt.xlabel('x'); plt.ylabel('A - B'); plt.title('Game class, c = 1 (' + ', '.join(f'{i}={c}' for i,c in enumerate(cls)) + ')', fontsize=9); plt.show()",
        "e02_continuous_payoffs": "import pandas as pd\nr = json.loads((WORK/'results/e02/diffusion_table.json').read_text())['results']\ndisplay(pd.DataFrame([{k: v for k, v in row.items() if k != 'v_at'} | {f'v({t})': x for t, x in row['v_at'].items()} for row in r['rows']]).T)",
        "e05_repeated_games": "r = json.loads((WORK/'results/e05/accounting_check.json').read_text())['results']\nprint('no-double-counting check (relative error):', [c['rel_error'] for c in r['cases']])\nprint(json.dumps(json.loads((WORK/'results/e05/state_dependence.json').read_text())['results'], indent=1))",
        "e06_verification": "r = json.loads((WORK/'results/e06/verification.json').read_text())['results']\nprint(json.dumps({k: r[k] for k in ('stage', 'perfect_threshold', 'forgiving_incentive', 'expected_coop_rounds_grim')}, indent=1))\nprint({k: round(v['mean'], 3) for k, v in r['mc'].items()})",
        "e07_innovation_networks": "r = json.loads((WORK/'results/e07/networks.json').read_text())['results']\nprint(json.dumps(r['symmetric'], indent=1)); print('agreement rho>1 vs threshold crossing:', r['agreement_rho_gt_1'], '| robust blow-up:', r['agreement_blowup_robust'], '| away from boundary:', r['agreement_blowup_away_from_boundary'])",
        "e08_concentration": "r = json.loads((WORK/'results/e08/network.json').read_text())['results']\nprint('identity max abs error:', r['identity_max_abs_err']); print(r['weight_sensitivity'])",
        "e09_externalities": "import pandas as pd\nr = json.loads((WORK/'results/e09/externalities.json').read_text())['results']\ndisplay(pd.DataFrame(r['actors']))",
        "e10_constraints": "r = json.loads((WORK/'results/e10/constraints.json').read_text())['results']\nprint({k: (v['diverged'], v['t_divergence_detected']) for k, v in r['variants'].items()})",
        "e11_governance": "import pandas as pd\nr = json.loads((WORK/'results/e11/governance.json').read_text())['results']\ndisplay(pd.DataFrame({k: {kk: v[kk] for kk in ('delta', 'delta_star_perfect', 'delta_star_noisy', 'sustainable_noisy')} for k, v in r['mechanisms'].items()}).T)",
        "e12_adaptation": "r = json.loads((WORK/'results/e12/adaptation.json').read_text())['results']\nfor p, v in r.items(): print(p, {k: round(s['max_gap'], 2) for k, s in v['scenarios'].items()})",
        "e13_empirical_diffusion": "r = json.loads((WORK/'results/e13/frontier_lag.json').read_text())['results']\nprint(json.dumps({k: r[k] for k in ('n_models', 'date_range', 'last_open_release', 'summary', 'window_sensitivity', 'vertical_gap_eci_mean', 'vertical_gap_in_months', 'lag_quantiles')}, indent=1))",
        "e14_comparative_framework": "r = json.loads((WORK/'results/e14/frameworks.json').read_text())['results']\nprint({k: (round(v['abs_rel_gap_final_mean'], 3), round(v['H_final_mean'], 3)) for k, v in r['frameworks'].items()})\nprint(r['b3_gamma_sweep'])",
    }
    return snippets[exp]


if __name__ == "__main__":
    build()
