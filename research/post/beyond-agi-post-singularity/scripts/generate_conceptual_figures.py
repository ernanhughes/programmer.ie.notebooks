"""POST-SINGULARITY-05 conceptual and teaching figures (F18, F19, F21).

These figures are NOT experimental results and are not part of E01-E14.
F18 and F21 are conceptual diagrams. F19 is an analytical teaching example whose
numbers are written to results/teaching/T01_repeated_sampling.json.
Style follows scripts/generate_figures.py (same palette and rcParams).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
from scipy.special import gammaln

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import generate_figures as gf  # noqa: E402  (palette, rcParams, finish)

plt = gf.plt
C, TEXT, TEXT2 = gf.C, gf.TEXT, gf.TEXT2
TEACH = ROOT / "results" / "teaching"
TEACH.mkdir(parents=True, exist_ok=True)


def coverage_independent(p, n):
    return 1.0 - (1.0 - p) ** n


def coverage_beta(mean, rho, n):
    """Coverage when each problem has its own success probability p_i ~ Beta(a, b).

    rho is the intra-problem correlation between attempts, 1/(a+b+1).
    E[(1-p)^n] = B(a, b+n) / B(a, b).
    """
    s = 1.0 / rho - 1.0
    a, b = mean * s, (1.0 - mean) * s
    log_fail = gammaln(b + n) + gammaln(s) - gammaln(b) - gammaln(s + n)
    return 1.0 - np.exp(log_fail)


def f19():
    n = np.unique(np.round(np.logspace(0, 3, 200)).astype(int))
    p = 0.05
    ind = coverage_independent(p, n)
    cor = coverage_beta(p, 0.3, n)
    reach = 0.7  # 30% of problems lie outside what the generator can express
    blind = reach * coverage_independent(p / reach, n)
    TEACH.joinpath("T01_repeated_sampling.json").write_text(json.dumps({
        "kind": "analytical teaching example (not an experiment)",
        "model": {"independent": "1-(1-p)^n", "correlated": "1-B(a,b+n)/B(a,b), p_i~Beta(a,b), mean p, rho=1/(a+b+1)",
                  "unreachable": "reach*(1-(1-p/reach)^n)"},
        "params": {"p": p, "rho": 0.3, "reach": reach},
        "at_n": {str(k): {"independent": float(coverage_independent(p, k)), "correlated": float(coverage_beta(p, 0.3, k)),
                          "unreachable": float(reach * coverage_independent(p / reach, k))} for k in (1, 10, 100, 1000)},
    }, indent=1))
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.plot(n, ind, color=C[0], label="Independent attempts")
    ax.plot(n, cor, color=C[1], label="Correlated attempts (shared difficulty)")
    ax.plot(n, blind, color=C[2], label="30% of problems unreachable")
    ax.axhline(reach, color=C[2], lw=1, ls=":")
    ax.set_xscale("log")
    ax.set_xlabel("Number of attempts per problem")
    ax.set_ylabel("Problems solved by any attempt")
    ax.set_ylim(0, 1.02)
    ax.set_title("More attempts help, until correlation or reach limits them")
    ax.legend(loc="upper left", fontsize=9)
    gf.note(ax, "Teaching example: every curve has a 5% single-attempt success rate. "
                "Coverage counts a correct candidate as found; it does not mean the system can recognise it.")
    gf.finish(fig, "F19", "Repeated attempts", "Analytical teaching example, not an experiment.", "teaching",
              ["results/teaching/T01_repeated_sampling.json"])


def f18():
    t = np.linspace(0, 10, 300)
    eff = np.exp(0.33 * t)
    gen_a = 1 + 0.12 * t
    gen_b = 1 + 0.12 * t + 0.0 * t
    gen_b = np.where(t < 6, gen_a, gen_a[np.searchsorted(t, 6)] + 1.6 * (1 - np.exp(-(t - 6))) + 0.12 * (t - 6))
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.plot(t, eff, color=C[0], label="Effectiveness: useful outcomes from familiar kinds of work")
    ax.plot(t, gen_a, color=C[1], label="Generality: ability to acquire unfamiliar capabilities")
    ax.plot(t[t >= 6], gen_b[t >= 6], color=C[1], ls="--", label="Generality if a new mechanism were found")
    ax.annotate("?", xy=(6, gen_a[np.searchsorted(t, 6)]), xytext=(6.25, 6.5), fontsize=16, color=TEXT,
                arrowprops=dict(arrowstyle="->", color=TEXT2))
    ax.set_xticks([]); ax.set_yticks([])
    ax.set_xlabel("Time")
    ax.set_ylabel("Capability (no common scale)")
    ax.set_title("Two kinds of progress need not move together")
    ax.legend(loc="upper left", fontsize=9)
    gf.note(ax, "Conceptual sketch. Neither curve is measured, and the two are not on a common scale.")
    gf.finish(fig, "F18", "Effectiveness and generality", "Conceptual figure.", "conceptual", [])


def _loop(ax, cx, cy, labels, color, title):
    r = 1.2
    k = len(labels)
    ang = np.pi / 2 - np.arange(k) * 2 * np.pi / k
    pts = [(cx + r * np.cos(a), cy + r * np.sin(a)) for a in ang]
    for i, (x, y) in enumerate(pts):
        ax.text(x, y, labels[i], ha="center", va="center", fontsize=9, color=TEXT,
                bbox=dict(boxstyle="round,pad=0.35", fc="#ffffff", ec=color, lw=1.5))
    for i in range(k):
        a0, a1 = ang[i] - 0.55, ang[(i + 1) % k] + 0.55
        if a1 > a0:
            a1 -= 2 * np.pi
        th = np.linspace(a0, a1, 30)
        xs, ys = cx + r * np.cos(th), cy + r * np.sin(th)
        ax.plot(xs, ys, color=color, lw=1.5)
        ax.annotate("", xy=(xs[-1], ys[-1]), xytext=(xs[-3], ys[-3]),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=1.5))
    ax.text(cx, cy + 1.9, title, ha="center", fontsize=11, fontweight="bold", color=TEXT)


def f21():
    fig, ax = plt.subplots(figsize=(8.4, 4.4))
    ax.set_xlim(-2.1, 7.1); ax.set_ylim(-1.7, 2.2); ax.axis("off"); ax.set_aspect("equal")
    _loop(ax, 0.0, 0.0, ["Perform a task", "Evaluate\nthe result", "Improve\nthe process", "Perform the\nnext task better"],
          C[0], "Improving performance")
    _loop(ax, 5.0, 0.0, ["Meet an unfamiliar\nenvironment", "Discover\nrelationships", "Form and test\nabstractions",
                         "Improve how\nlearning happens"], C[1], "Improving learning")
    ax.set_title("Two different things recursion can improve")
    gf.note(ax, "Conceptual. Neither loop guarantees cumulative improvement; each needs its own evidence.")
    gf.finish(fig, "F21", "Two recursive loops", "Conceptual figure.", "conceptual", [])


def _box(ax, x, y, w, h, text, ec, fc="#ffffff", fs=9.5, lw=1.5, bold=False, ls="-"):
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=fc, ec=ec, lw=lw, ls=ls))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=TEXT, fontweight="bold" if bold else "normal")


def f22():
    """Effective intelligence belongs to a system, not only to a model."""
    fig, ax = plt.subplots(figsize=(8.0, 5.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.6); ax.axis("off")
    from matplotlib.patches import FancyBboxPatch
    ax.add_patch(FancyBboxPatch((0.25, 0.35), 9.5, 5.5, boxstyle="round,pad=0.02,rounding_size=0.25",
                                fc="#f5f9fe", ec=C[0], lw=1.5, ls="--"))
    ax.text(5, 5.55, "The system whose effective intelligence we observe", ha="center", fontsize=10.5, color=C[0], fontweight="bold")
    _box(ax, 5, 3.05, 2.2, 1.0, "Model", C[1], fc="#fff3ec", fs=12, bold=True)
    around = [(2.0, 4.45, "Person directing it\n(goals, judgement)"), (8.0, 4.45, "Tools and code\nexecution"),
              (1.75, 3.05, "Memory, notes,\nrepositories"), (8.25, 3.05, "Tests and\nverification"),
              (2.0, 1.65, "Search and\nmany attempts"), (8.0, 1.65, "Review by an\nindependent checker")]
    for x, y, t in around:
        _box(ax, x, y, 2.5, 0.95, t, TEXT2)
        sx = 1 if x > 5 else -1
        if abs(y - 3.05) < 0.1:
            p0, p1 = (x - sx * 1.25, y), (5 + sx * 1.1, y)
        else:
            sy = 1 if y > 3.05 else -1
            p0, p1 = (x - sx * 0.6, y - sy * 0.48), (5 + sx * 0.8, 3.05 + sy * 0.5)
        ax.annotate("", xy=p1, xytext=p0, arrowprops=dict(arrowstyle="<->", color=TEXT2, lw=1.0, shrinkA=2, shrinkB=2))
    ax.text(5, 0.7, "Propose  →  check  →  correct  →  propose again", ha="center", fontsize=10, color=TEXT)
    ax.set_title("A model is one component of what produces the result")
    gf.note(ax, "Conceptual. Improving any component can raise what the whole system achieves without changing the model.")
    gf.finish(fig, "F22", "System and model", "Conceptual figure.", "conceptual", [])


def f20():
    """Raw activity, gross useful output and net value (the hypothetical arithmetic of Section 3)."""
    fig, ax = plt.subplots(figsize=(7.6, 3.9))
    labels = ["Raw activity\n(1,000× speed × 1,000 copies)", "Gross useful output\n(if 1% survives)", "Net value\n(after errors and checking)"]
    vals = [1e6, 1e4]
    ys = [2, 1, 0]
    ax.barh(ys[0], vals[0], color=C[0], height=0.55)
    ax.barh(ys[1], vals[1], color=C[2], height=0.55)
    ax.barh(ys[2], 1e4, color="none", edgecolor=C[1], ls="--", lw=1.5, height=0.55)
    ax.text(1.2e6, ys[0], "1,000,000×", va="center", fontsize=10, color=TEXT)
    ax.text(1.2e4, ys[1], "10,000×", va="center", fontsize=10, color=TEXT)
    ax.text(1.2e4, ys[2], "less, by an unknown amount;\nnegative if wrong output is costly", va="center", fontsize=9.5, color=TEXT)
    ax.set_xscale("log"); ax.set_xlim(1, 3e8)
    ax.set_yticks(ys); ax.set_yticklabels(labels, fontsize=9.5)
    ax.set_xlabel("Multiple of one competent person's output (log scale)")
    ax.grid(axis="y", visible=False)
    ax.set_title("More activity is not proportionally more value")
    gf.note(ax, "Hypothetical arithmetic from Section 3, not a measurement. Net value subtracts the cost of harmful output and of checking.")
    gf.finish(fig, "F20", "Amplification accounting", "Hypothetical arithmetic; conceptual.", "conceptual", [])


def f24():
    """Classification of RAND's game by D = (0.5 - x)(A - B) relative to the shared risk cost c > 0."""
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    ax.set_xlim(-3, 7); ax.set_ylim(-1.6, 2.4); ax.axis("off")
    ax.annotate("", xy=(6.9, 0), xytext=(-2.9, 0), arrowprops=dict(arrowstyle="-|>", color=TEXT, lw=1.3))
    ax.text(6.9, -0.38, "D = (0.5 − x)(A − B)", ha="right", fontsize=10, color=TEXT)
    for xv, lab in [(0, "D = 0"), (3, "D = c")]:
        ax.plot([xv, xv], [-0.18, 0.18], color=TEXT, lw=1.5)
        ax.text(xv, -0.42, lab, ha="center", fontsize=10, color=TEXT)
    regions = [(-1.5, "Restraint dominates", "Accelerating never pays", C[2]),
               (1.5, "Stag hunt", "Mutual restraint and mutual\nacceleration are both stable", C[0]),
               (5.0, "Prisoner's dilemma", "Each side accelerates,\nalthough both prefer restraint", C[1])]
    for xc, h, b, col in regions:
        ax.text(xc, 1.65, h, ha="center", fontsize=11, fontweight="bold", color=col)
        ax.text(xc, 0.85, b, ha="center", va="center", fontsize=9.2, color=TEXT)
    ax.text(0, -1.1, "tie: P = S", ha="center", fontsize=9, color=TEXT2)
    ax.text(3, -1.1, "tie: T = R", ha="center", fontsize=9, color=TEXT2)
    ax.set_title("RAND's game depends on one quantity compared with the shared risk cost c")
    gf.note(ax, "For c > 0. At the two boundaries one pair of payoffs is tied, so the classification there is not strict.")
    gf.finish(fig, "F24", "RAND classification", "Derived from the payoff identities; conceptual.", "conceptual", [])


def f25():
    """Generality relative to classes of environment."""
    from matplotlib.patches import Ellipse, FancyBboxPatch
    fig, ax = plt.subplots(figsize=(8.0, 5.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.axis("off"); ax.set_aspect("equal")
    ax.add_patch(FancyBboxPatch((0.2, 0.2), 9.6, 5.6, boxstyle="round,pad=0.02,rounding_size=0.2", fc="#fafafa", ec="#bbbbbb", lw=1))
    ax.text(5, 5.45, "All conceivable environments: no learner is better than any other on average", ha="center", fontsize=9.5, color=TEXT2)
    ax.add_patch(Ellipse((3.7, 2.9), 5.0, 3.6, fc=C[1], alpha=0.16, ec=C[1], lw=1.6))
    ax.add_patch(Ellipse((6.3, 2.9), 5.0, 3.6, fc=C[0], alpha=0.16, ec=C[0], lw=1.6))
    ax.text(2.3, 3.5, "Environments human\ncognition developed in", ha="center", fontsize=9.5, color=TEXT, fontweight="bold")
    ax.text(2.3, 2.5, "bodies, physical objects,\nsocial life, perception", ha="center", fontsize=8.8, color=TEXT2)
    ax.text(7.7, 3.5, "Computational\nenvironments", ha="center", fontsize=9.5, color=TEXT, fontweight="bold")
    ax.text(7.7, 2.5, "programs, distributed state,\ninformation dependencies,\ncomputational cost", ha="center", fontsize=8.8, color=TEXT2)
    ax.text(5, 2.95, "shared:\nlanguage,\nmathematics,\nabstraction", ha="center", va="center", fontsize=8.8, color=TEXT)
    ax.text(5, 0.6, "Question: how efficiently can a learner acquire and transfer capabilities across increasingly unfamiliar classes?",
            ha="center", fontsize=9, color=TEXT)
    ax.set_title("General relative to what?")
    gf.note(ax, "Conceptual sketch of a research question, not a result. Region sizes mean nothing.")
    gf.finish(fig, "F25", "Relative generality", "Conceptual figure.", "conceptual", [])


def f26():
    """Proposed fixed-model experiment: arms and budget accounting."""
    fig, ax = plt.subplots(figsize=(8.6, 4.9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6.2); ax.axis("off")
    arms = [("A", "Fixed model, nothing kept between environments"), ("B", "+ more computation"),
            ("C", "+ persistent memory"), ("D", "+ discovers and reuses abstractions"),
            ("E", "+ runs its own experiments"), ("F", "+ keeps changes to how it learns")]
    for i, (k, t) in enumerate(arms):
        y = 5.2 - i * 0.82
        _box(ax, 0.75, y, 0.7, 0.6, k, C[0] if k != "B" else C[3], fs=11, bold=True)
        ax.text(1.35, y, t, va="center", fontsize=9.8, color=TEXT)
    ax.plot([6.0, 6.0], [0.6, 5.6], color="#dddddd", lw=1)
    notes = [(4.9, C[0], "Equal-budget comparisons", "A, C, D, E and F share one total budget\nof computation, attempts and observations"),
             (3.25, C[3], "Scaling control", "B is given more computation and nothing else,\nto measure what extra compute alone buys"),
             (1.6, TEXT2, "Matched controls", "Same memory and tool access, with retention\nor reuse disabled, to isolate the mechanism")]
    for y, col, h, b in notes:
        ax.text(6.25, y + 0.3, h, fontsize=10, fontweight="bold", color=col)
        ax.text(6.25, y - 0.25, b, fontsize=8.8, color=TEXT, va="center")
    ax.set_title("A proposed experiment: hold the model fixed, change what surrounds it")
    gf.note(ax, "A plan, not a result. None of these experiments has been run. Measured outcome: speed and reliability of learning held-out environment families.")
    gf.finish(fig, "F26", "Proposed experiment design", "Conceptual figure; proposed, not run.", "conceptual", [])


if __name__ == "__main__":
    f18(); f19(); f21(); f20(); f22(); f24(); f25(); f26()
    print(json.dumps(gf.MANIFEST, indent=1))
