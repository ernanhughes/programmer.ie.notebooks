"""Generate publication figures F01-F17 (SVG primary, PNG secondary) from stored experiment results.

Every result figure reads results/<exp>/<artifact>.json; no figure recomputes a model silently.
Conceptual figures (F01, F02) are labelled 'conceptual' in the manifest.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "results"
OUT_SVG = ROOT / "figures" / "svg"
OUT_PNG = ROOT / "figures" / "png"
OUT_SVG.mkdir(parents=True, exist_ok=True)
OUT_PNG.mkdir(parents=True, exist_ok=True)

# Reference palette (dataviz skill, light mode), fixed order, never cycled
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
TEXT, TEXT2, GRID, SURF = "#191919", "#666666", "#e6e6e6", "#ffffff"
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#eef5fd", "#9cc4f1", "#257de0", "#0d3f7a"])
DIV = LinearSegmentedColormap.from_list("div", ["#257de0", "#f2f2f2", "#f47230"])

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": TEXT2, "axes.labelcolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "lines.linewidth": 2.0, "figure.facecolor": SURF,
    "axes.facecolor": SURF, "svg.fonttype": "none", "legend.frameon": False, "axes.titlesize": 12,
    "axes.titleweight": "bold", "axes.titlelocation": "left", "svg.hashsalt": "post-singularity-01",
})

MANIFEST = []


def load(exp, name):
    return json.loads((RES / exp / f"{name}.json").read_text())["results"]


def num(v):
    if isinstance(v, str):
        return {"NaN": math.nan, "Infinity": math.inf, "-Infinity": -math.inf}.get(v, math.nan)
    if v is None:
        return math.nan
    return v


def arr(x):
    a = np.array(x, dtype=object)
    return np.vectorize(num, otypes=[float])(a) if a.dtype == object else np.asarray(x, float)


NOTES = {}


def finish(fig, fid, title, caption, kind, sources):
    import textwrap
    txt = NOTES.pop(id(fig), None)
    if txt:
        wrapped = "\n".join(textwrap.wrap(txt, width=int(fig.get_figwidth() * 15)))
        nlines = wrapped.count("\n") + 1
        fig.text(0.01, 0.01, wrapped, fontsize=8.5, color=TEXT2, va="bottom", ha="left")
        fig.tight_layout(rect=[0, 0.035 * nlines + 0.02, 1, 1])
    else:
        fig.tight_layout()
    fig.savefig(OUT_SVG / f"{fid}.svg", format="svg", metadata={"Date": None})
    fig.savefig(OUT_PNG / f"{fid}.png", dpi=200, metadata={"Software": None})
    plt.close(fig)
    import hashlib
    src_hash = hashlib.sha256(b"".join((ROOT / s_).read_bytes() for s_ in sources if (ROOT / s_).exists())
                              + Path(__file__).read_bytes()).hexdigest()
    MANIFEST.append({"id": fid, "title": title, "caption": caption, "data": kind, "sources": sources, "inputs_sha256": src_hash,
                     "svg": f"figures/svg/{fid}.svg", "png": f"figures/png/{fid}.png"})


def note(ax, text):
    NOTES[id(ax.figure)] = text


# ----------------------------------------------------------------------------- F01 four scenarios
def f01():
    fig, ax = plt.subplots(figsize=(7.2, 5.0))
    ax.set_xlim(0, 2); ax.set_ylim(0, 2); ax.axis("off")
    cells = {(0, 1): ("AGI, no singularity", "A general system arrives;\ngrowth stays bounded by\nbottlenecks and diffusion"),
             (1, 1): ("AGI and singularity", "The conventional story:\na discrete threshold triggers\nexplosive feedback"),
             (0, 0): ("Neither", "Continuous, ordinary\nexponential progress"),
             (1, 0): ("Singularity without AGI", "This article's scenario:\ndistributed recursive feedback,\nno terminal threshold")}
    for (i, j), (h, b) in cells.items():
        hl = (i, j) == (1, 0)
        ax.add_patch(plt.Rectangle((i + 0.04, j + 0.04), 0.92, 0.92, facecolor="#eef5fd" if hl else "#f7f7f7",
                                   edgecolor=C[0] if hl else "#cccccc", linewidth=2.0 if hl else 1.0))
        ax.text(i + 0.5, j + 0.72, h, ha="center", fontsize=12, fontweight="bold", color=TEXT)
        ax.text(i + 0.5, j + 0.38, b, ha="center", va="center", fontsize=9.5, color=TEXT2)
    ax.text(0.5, -0.06, "No explosive feedback", ha="center", color=TEXT2, fontsize=9)
    ax.text(1.5, -0.06, "Explosive feedback (singularity)", ha="center", color=TEXT2, fontsize=9)
    ax.text(-0.06, 0.5, "No discrete AGI", rotation=90, va="center", color=TEXT2, fontsize=9)
    ax.text(-0.06, 1.5, "Discrete AGI", rotation=90, va="center", color=TEXT2, fontsize=9)
    ax.set_title("Two independent propositions, four worlds")
    finish(fig, "F01", "Four scenarios", "AGI and the singularity are logically independent. The article examines the lower-right cell. Conceptual figure.",
           "conceptual", [])


# ----------------------------------------------------------------------------- F02 innovation network
def f02():
    labels = ["Algorithms", "Software", "Research\nproductivity", "Evaluation", "Hardware", "Deployment"]
    beta = np.array(load("e07", "networks")["default"][2]["rho"]) if False else None
    from post_singularity import growth as gr  # structure only (same matrix as E07 default network)
    B = gr.default_network(1.0)["beta"]
    n = len(labels)
    ang = np.linspace(np.pi / 2, np.pi / 2 - 2 * np.pi, n, endpoint=False)
    xy = np.c_[np.cos(ang), np.sin(ang)]
    fig, ax = plt.subplots(figsize=(6.4, 6.0)); ax.axis("off"); ax.set_aspect("equal")
    for i in range(n):
        for j in range(n):
            if i != j and B[i, j] > 0:
                w = B[i, j]
                ax.annotate("", xy=xy[i] * 0.83, xytext=xy[j] * 0.83,
                            arrowprops=dict(arrowstyle="-|>", color=C[0], lw=0.6 + 6 * w, alpha=0.35 + 2 * w,
                                            connectionstyle="arc3,rad=0.12", shrinkA=18, shrinkB=18))
    for k, (x, y) in enumerate(xy):
        ax.add_patch(plt.Circle((x * 0.83, y * 0.83), 0.17, facecolor=SURF, edgecolor=TEXT2, lw=1.2, zorder=3))
        ax.text(x * 1.12, y * 1.12, labels[k], ha="center", va="center", fontsize=9.5, color=TEXT)
    ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.35, 1.35)
    ax.set_title("A distributed innovation network")
    ax.text(0, -1.32, f"Arrow width ~ cross-sector exponent beta_ij (E07 default network). Spectral radius = {gr.spectral_radius(B):.2f}.",
            ha="center", fontsize=8.5, color=TEXT2)
    finish(fig, "F02", "Distributed innovation network", "Feedback runs between technological domains rather than through one general agent. Illustrative exponents from the E07 default network.",
           "illustrative", ["src/post_singularity/growth.py:default_network"])


# ----------------------------------------------------------------------------- F03 growth regimes
def f03():
    d = load("e07", "networks")["single"]
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    names = {"-0.3": ("Subexponential (phi = -0.3)", C[2]), "0.0": ("Exponential (phi = 0)", C[0]), "0.3": ("Superexponential (phi = 0.3)", C[1])}
    for k, (lab, col) in names.items():
        t = arr(d[k]["t"]); K = arr(d[k]["K"])
        m = np.isfinite(K) & (K < 1e3)
        ax.plot(t[m], K[m], color=col, label=lab)
    ts = num(d["0.3"]["t_star"])
    ax.axvline(ts, color=TEXT2, lw=1, ls="--")
    ax.text(ts - 1, 3, f"formal divergence\nt* = {ts:.1f} months", ha="right", fontsize=9, color=TEXT2)
    ax.set_yscale("log"); ax.set_xlabel("Time (months)"); ax.set_ylabel("Knowledge index K (log scale)")
    ax.legend(loc="upper left"); ax.set_title("Only phi > 0 produces finite-time divergence")
    note(ax, "Unconstrained dK/dt = kappa K^(1+phi), K0 = 1, kappa = 0.05/month. Mathematical trajectories, not forecasts. Source: results/e07/networks.json")
    finish(fig, "F03", "Growth regimes", "Sub-, ordinary and superexponential solutions of the same model. Divergence is a property of the unconstrained equation.",
           "illustrative", ["results/e07/networks.json"])


# ----------------------------------------------------------------------------- F04 terminal vs continuous
def f04():
    d = load("e14", "frameworks")["frameworks"]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.4))
    for f, col, lab in (("B1", C[1], "B1 terminal race"), ("B2", C[0], "B2 continuous competition")):
        t = arr(d[f]["t"])
        axes[0].plot(t, arr(d[f]["q_mean"]), color=col, label=lab)
        axes[1].plot(t, arr(d[f]["abs_rel_gap_mean"]), color=col, label=lab)
        axes[1].fill_between(t, arr(d[f]["abs_rel_gap_q10"]), arr(d[f]["abs_rel_gap_q90"]), color=col, alpha=0.15, lw=0)
    axes[0].axhline(0, color=TEXT2, lw=1)
    axes[0].set_ylabel("Acceleration margin q = (0.5-x)F - c"); axes[0].set_xlabel("Time (months)")
    axes[0].set_title("Incentive to accelerate"); axes[0].legend(loc="center left", fontsize=9)
    axes[1].set_ylabel("|L1 - L2| / (L1 + L2)"); axes[1].set_xlabel("Time (months)")
    axes[1].set_title("Relative frontier gap")
    med = num(d["B1"]["crossed_median"])
    for a in axes:
        a.axvline(med, color=TEXT2, ls="--", lw=1)
    axes[1].text(med - 2, 0.5, "median threshold\ncrossing (B1)", fontsize=8.5, color=TEXT2, ha="right")
    note(axes[0], "200 seeds per framework, shared parameters (E14). The B1 incentive spike and post-threshold lock-in are assumptions of the terminal-race framework, not model outputs. Source: results/e14/frameworks.json")
    finish(fig, "F04", "Terminal versus continuous competition", "In a terminal race the acceleration incentive spikes as the threshold approaches and the gap locks in after it; under continuous competition both stay bounded.",
           "illustrative", ["results/e14/frameworks.json"])


# ----------------------------------------------------------------------------- F05 diffusion vs compounding
def f05():
    d = load("e04", "trajectories")
    t = arr(d["t"]); lam = d["lambda"]
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    series = [("0.0", "Pure diffusion (gamma = 0)", C[0]), ("0.03", "gamma = 0.03/month", C[2]),
              (repr(lam) if repr(lam) in d["v"] else str(lam), "gamma = lambda (persistent)", C[6]), ("0.14", "gamma = 0.14/month", C[1])]
    for key, lab, col in series:
        key = key if key in d["v"] else [k for k in d["v"] if abs(float(k) - lam) < 1e-12][0]
        v = arr(d["v"][key]); ax.plot(t, v, color=col, label=lab)
        ax.text(t[-1] + 0.5, v[-1], f"{v[-1]:.1f}", va="center", fontsize=9, color=TEXT)
    ax.set_xlabel("Months after the breakthrough"); ax.set_ylabel("Exclusive advantage flow v(t) (utility/month)")
    ax.set_xlim(0, 39); ax.legend(loc="upper left"); ax.set_title("Diffusion erodes a lead; compounding can outrun it")
    note(ax, f"v0 = 100 utility/month, diffusion half-life 6 months (lambda = {lam:.4f}/month). Illustrative. Source: results/e04/trajectories.json")
    finish(fig, "F05", "Pure diffusion versus recursive compounding", "Advantage flow under diffusion alone and with exclusive compounding.",
           "illustrative", ["results/e04/trajectories.json"])


# ----------------------------------------------------------------------------- F06 value surface
def f06():
    d = load("e03", "value_surface")
    hl = arr(d["half_lives"]); g = arr(d["gammas"]); Fm = arr(d["F_per_unit_v0"])
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    Z = np.log10(np.where(np.isfinite(Fm), Fm, np.nan))
    im = ax.pcolormesh(g, hl, Z, cmap=SEQ, shading="auto", rasterized=True)
    cb = fig.colorbar(im, ax=ax); cb.set_label("log10 of F / v0 (months)")
    lam_line = 0.01 + np.log(2) / hl
    ax.plot(lam_line, hl, color=TEXT, lw=1.5)
    ax.set_xlim(0, 0.2)
    ax.text(0.105, 12.0, "gamma >= lambda + r:\ninfinite-horizon value undefined", fontsize=9, color=TEXT)
    ax.set_xlabel("Exclusive compounding gamma (per month)"); ax.set_ylabel("Diffusion half-life (months)")
    ax.set_title("Discounted value of leadership")
    ax.grid(False)
    note(ax, "r = 0.01/month. Blank region: the linear model diverges (not infinite real value). Source: results/e03/value_surface.json")
    finish(fig, "F06", "Discounted leadership value", "Leadership value rises with slower diffusion and stronger compounding and is undefined beyond the divergence boundary.",
           "illustrative", ["results/e03/value_surface.json"])


# ----------------------------------------------------------------------------- F07 acceleration phase diagram
def f07():
    d = load("e04", "acceleration_phase")
    hl = arr(d["half_lives"]); g = arr(d["gammas"]); M = arr(d["margin"])
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    Mc = np.clip(np.where(np.isfinite(M), M, 3000), -300, 3000)
    im = ax.pcolormesh(g, hl, Mc, cmap=DIV, norm=TwoSlopeNorm(0, -300, 3000), shading="auto", rasterized=True)
    cs = ax.contour(g, hl, np.where(np.isfinite(M), M, 1e6), levels=[0], colors=[TEXT], linewidths=1.5)
    cb = fig.colorbar(im, ax=ax); cb.set_label("Margin (0.5-x)F - c (clipped)")
    ax.text(0.005, 3, "Restraint preferred\n(stag hunt)", color=TEXT, fontsize=9.5)
    ax.text(0.10, 18, "Unilateral acceleration pays\n(prisoner's dilemma)", color=TEXT, fontsize=9.5)
    ax.set_xlabel("Exclusive compounding gamma (per month)"); ax.set_ylabel("Diffusion half-life (months)")
    ax.set_title("When does unilateral acceleration pay?"); ax.grid(False)
    note(ax, f"x = {d['x']}, c = {d['c']}, v0 = {d['v0']} utility/month, r = 0.01. Black line: margin = 0. Source: results/e04/acceleration_phase.json")
    finish(fig, "F07", "Acceleration-incentive phase diagram", "The diffusion-adjusted RAND condition over diffusion half-life and compounding rate.",
           "illustrative", ["results/e04/acceleration_phase.json"])


# ----------------------------------------------------------------------------- F08 threshold
def f08():
    d = load("e05", "thresholds")
    lg = arr(d["lambda_grid"])
    fig, ax = plt.subplots(figsize=(7.2, 4.6))
    for (k, col) in zip(("0.0", "0.03", "0.06"), (C[0], C[2], C[1])):
        ax.plot(np.log(2) / lg, arr(d["slices"][k]), color=col, label=f"gamma = {k}/month")
    ax.axhline(d["delta_available"], color=TEXT2, ls="--", lw=1)
    ax.text(24.5, d["delta_available"] - 0.06, f"available delta = {d['delta_available']:.3f}", ha="right", fontsize=9, color=TEXT2)
    ax.set_xlabel("Diffusion half-life (months)"); ax.set_ylabel("Grim-trigger threshold delta*")
    ax.set_xlim(1, 25); ax.set_ylim(0, 1.02); ax.legend(loc="lower right")
    ax.set_title("What it takes to sustain restraint")
    note(ax, f"delta* = 1 - c/((0.5-x)F), x = 0.2, round = 3 months, v0 = {d['v0_round']:.0f}, c = {d['c_round']:.0f}; available delta = {d['delta_available']:.3f}. Source: results/e05/thresholds.json")
    finish(fig, "F08", "Repeated-game cooperation threshold", "Restraint is sustainable when the per-round discount factor exceeds delta*.",
           "illustrative", ["results/e05/thresholds.json"])


# ----------------------------------------------------------------------------- F09 heatmap of delta*
def f09():
    d = load("e05", "thresholds")
    hl = arr(d["half_lives"]); g = arr(d["gammas"]); D = arr(d["delta_star"])
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    im = ax.pcolormesh(g, hl, D, cmap=SEQ, vmin=0.5, vmax=1, shading="auto", rasterized=True)
    ax.contour(g, hl, D, levels=[d["delta_available"]], colors=[C[1]], linewidths=2)
    cb = fig.colorbar(im, ax=ax, extend="min"); cb.set_label("delta* (threshold for restraint)")
    ax.text(0.12, 20, "restraint\nunsustainable", fontsize=9.5, color=SURF)
    ax.text(0.005, 2.0, "restraint sustainable", fontsize=9.5, color=TEXT)
    ax.set_xlabel("Exclusive compounding gamma (per month)"); ax.set_ylabel("Diffusion half-life (months)")
    ax.set_title("Diffusion versus compounding decides cooperation"); ax.grid(False)
    note(ax, f"Orange line: delta* equals the available delta ({d['delta_available']:.3f}). x = 0.2, three-month rounds, v0 = {d['v0_round']:.0f}, c = {d['c_round']:.0f} per round; colour scale clipped at 0.5. Source: results/e05/thresholds.json")
    finish(fig, "F09", "Diffusion and compounding effects on cooperation", "Region where grim-trigger restraint is self-enforcing.",
           "illustrative", ["results/e05/thresholds.json"])


# ----------------------------------------------------------------------------- F10 growth vs concentration
def f10():
    ce = load("e08", "counterexamples")
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.8))
    e = ce["equal_proportional"]; k = np.arange(4)
    axes[0].plot(k, arr(e["Q"]) / arr(e["Q"])[0], color=C[0], marker="o", label="Aggregate Q (indexed)")
    axes[0].plot(k, arr(e["abs_gap"]) / arr(e["abs_gap"])[0], color=C[1], marker="o", label="Absolute gap (indexed)")
    axes[0].plot(k, arr(e["H"]) / arr(e["H"])[0], color=C[2], marker="o", label="HHI (indexed)")
    axes[0].set_title("Equal % growth"); axes[0].set_xlabel("Period"); axes[0].legend(fontsize=8.5, loc="upper left")
    dd = ce["concentration_despite_decline"]
    axes[1].bar([0, 1], arr(dd["Q"]), color=C[0], width=0.4, label="Aggregate Q")
    ax2v = arr(dd["H"])
    axes[1].set_xticks([0, 1], ["before", "after"]); axes[1].set_title("Decline, more concentration")
    for i, h in enumerate(ax2v):
        axes[1].text(i, arr(dd["Q"])[i] + 0.08, f"HHI {h:.3f}", ha="center", fontsize=9, color=TEXT)
    axes[1].set_ylim(0, 3.5)
    axes[1].set_ylabel("Aggregate capability")
    ad = ce["asymmetric_diffusion"]
    axes[2].plot(arr(ad["t"]), arr(ad["share0"]), color=C[6]); axes[2].set_title("One-way diffusion")
    axes[2].set_xlabel("Months"); axes[2].set_ylabel("Share of absorbing participant")
    note(axes[0], "Analytical counterexamples (E08). Source: results/e08/counterexamples.json")
    finish(fig, "F10", "Aggregate growth versus relative concentration", "Aggregate growth, absolute differences and relative concentration move independently.",
           "illustrative", ["results/e08/counterexamples.json"])


# ----------------------------------------------------------------------------- F11 two-player
def f11():
    tp = load("e08", "two_player")
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    for (k, col) in zip(("0.0", "0.005", "0.02", "0.05"), (C[1], C[3], C[0], C[2])):
        s = tp["sims"][k]
        axes[0].plot(arr(s["t"]), arr(s["p"]), color=col, label=f"d = {k}")
    axes[0].set_xlabel("Months"); axes[0].set_ylabel("Share p of faster grower"); axes[0].legend(loc="lower right")
    axes[0].set_title("Shares converge to p*")
    axes[1].plot(arr(tp["d_grid"]), arr(tp["p_star"]), color=C[0])
    axes[1].set_xlabel("Diffusion rate d (per month)"); axes[1].set_ylabel("Equilibrium share p*")
    axes[1].set_title("Diffusion caps the share")
    note(axes[0], "g1 = 0.06, g2 = 0.03 per month, L(0) = (1, 1). Source: results/e08/two_player.json")
    finish(fig, "F11", "Two-participant leadership dynamics", "Equilibrium share p* = [(D-2d)+sqrt(D^2+4d^2)]/(2D) with D = g1-g2.",
           "illustrative", ["results/e08/two_player.json"])


# ----------------------------------------------------------------------------- F12 network distributions
def f12():
    nw = load("e08", "network")
    t = arr(nw["t"]); L = arr(nw["L"])
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
    for i in range(min(L.shape[1], 5)):
        axes[0].plot(t, L[:, i], color=C[i], label=f"participant {i + 1}")
    axes[0].set_yscale("log"); axes[0].set_xlabel("Months"); axes[0].set_ylabel("Leadership score (log)")
    axes[0].legend(fontsize=8.5, loc="upper left"); axes[0].set_title("Capability-vector network")
    dec = nw["decomposition"]
    for key, col in (("recursive", C[1]), ("diffusion", C[0]), ("exogenous", C[2])):
        axes[1].plot(t, [num(x[key]) for x in dec], color=col, label=key)
    axes[1].axhline(0, color=TEXT2, lw=1); axes[1].set_xlabel("Months"); axes[1].set_ylabel("Contribution to dH/dt")
    axes[1].legend(loc="upper right"); axes[1].set_title("What moves concentration")
    note(axes[0], "5 participants x 6 capability dimensions, equal weights. Illustrative. Source: results/e08/network.json")
    finish(fig, "F12", "Network diffusion and heterogeneous capabilities", "Exact decomposition of dH/dt into recursive improvement, diffusion and exogenous innovation.",
           "illustrative", ["results/e08/network.json"])


# ----------------------------------------------------------------------------- F13 constraints
def f13():
    d = load("e10", "constraints")["variants"]
    fig, ax = plt.subplots(figsize=(7.6, 4.6))
    order = [("unconstrained", C[1]), ("depreciation", C[3]), ("experimental_delay", C[4]),
             ("compute_energy_cap", C[6]), ("research_difficulty", C[2]), ("saturation", C[0])]
    for name, col in order:
        t = arr(d[name]["t"]); K = arr(d[name]["K"])
        lab = name.replace("_", " ") + (" (diverges)" if d[name]["diverged"] else "")
        ax.plot(t, K, color=col, label=lab)
    ax.set_yscale("log"); ax.set_ylim(0.8, 2e9); ax.set_xlabel("Months"); ax.set_ylabel("Knowledge index K (log)")
    ax.legend(fontsize=8.5, loc="upper left"); ax.set_title("Bottlenecks remove divergence; delays only postpone it")
    note(ax, "Common core phi = 0.3, kappa = 0.05. Curves stop at K = 1e9 when divergence is detected. Source: results/e10/constraints.json")
    finish(fig, "F13", "Resource-constrained innovation", "Depreciation and delay postpone finite-time divergence; saturation, rising difficulty and capped feedback remove it.",
           "illustrative", ["results/e10/constraints.json"])


# ----------------------------------------------------------------------------- F14 empirical lag
def f14():
    d = load("e13", "frontier_lag")
    import datetime as dt
    p = lambda s: dt.datetime.strptime(s, "%Y-%m-%d")
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))
    for key, col, lab in (("closed_frontier", C[1], "Closed (API/hosted) frontier"), ("open_frontier", C[0], "Open-weight frontier")):
        axes[0].step([p(x) for x in d[key]["date"]], d[key]["eci"], where="post", color=col, label=lab)
    axes[0].set_ylabel("Epoch Capabilities Index"); axes[0].legend(loc="upper left", fontsize=8.5)
    axes[0].set_title("Frontiers (ECI extract)")
    axes[1].plot([p(x) for x in d["daily"]["date"]], arr(d["daily"]["lag_months"]), color=C[0], lw=1.6)
    axes[1].axhline(d["summary"]["median_lag"], color=TEXT2, ls="--", lw=1)
    axes[1].text(p(d["daily"]["date"][2]), d["summary"]["median_lag"] + 0.4,
                 f"median {d['summary']['median_lag']:.1f} months", fontsize=8.5, color=TEXT2)
    axes[1].set_ylabel("Horizontal lag (months)"); axes[1].set_title("Open models' time lag")
    import matplotlib.dates as mdates
    for a in axes:
        a.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
        a.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
        a.tick_params(axis="x", rotation=30, labelsize=9)
    note(axes[0], "Data: Epoch AI benchmarked_models.csv (official file, retrieved 2 Dec 2026; models to Sep 2025). Descriptive only. Source: results/e13/frontier_lag.json")
    finish(fig, "F14", "Open versus closed frontier gap", "A bounded, fluctuating lag. A capability lag is not a diffusion half-life.",
           "empirical", ["results/e13/frontier_lag.json", "data/raw/epoch_benchmarked_models.csv"])


# ----------------------------------------------------------------------------- F15 externalities
def f15():
    d = load("e09", "externalities")
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.3))
    acts = d["actors"]; names = [a["actor"].replace("_", " ") for a in acts]
    y = np.arange(len(acts))
    axes[0].barh(y + 0.2, [a["a_private"] for a in acts], height=0.38, color=C[1], label="privately optimal")
    axes[0].barh(y - 0.2, [a["a_social"] for a in acts], height=0.38, color=C[0], label="socially optimal")
    axes[0].set_yticks(y, names); axes[0].set_xlabel("Acceleration intensity a"); axes[0].legend(loc="lower right", fontsize=8.5)
    axes[0].set_title("Who accelerates, and who should"); axes[0].invert_yaxis()
    sw = d["sweep"]; th = [s["theta"] for s in sw]
    axes[1].plot(th, [s["welfare"] for s in sw], color=C[0], label="expected welfare")
    axes[1].plot(th, [s["mc_cvar_5"] for s in sw], color=C[7], label="CVaR 5% (tail)")
    axes[1].axhline(d["welfare_social"], color=TEXT2, ls="--", lw=1)
    axes[1].text(0.02, d["welfare_social"] + 0.15, "social optimum", fontsize=8.5, color=TEXT2)
    axes[1].set_xlabel("Share of own harms internalised (theta)"); axes[1].set_ylabel("Welfare (utility)")
    axes[1].legend(loc="lower right", fontsize=8.5); axes[1].set_title("Internalising harms")
    note(axes[0], "Illustrative parameters; mechanism, not calibration. 20,000 Monte Carlo draws. Source: results/e09/externalities.json")
    finish(fig, "F15", "Multi-level benefits and externalities", "Captured benefits drive private acceleration above the social optimum; internalising harms narrows but does not close the gap while catastrophe risk is shared.",
           "illustrative", ["results/e09/externalities.json"])


# ----------------------------------------------------------------------------- F16 adaptation
def f16():
    d = load("e12", "adaptation")["exponential"]
    t = arr(d["t"])
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    for (k, col, lab) in (("slow", C[1], "slow institutions (eta = 0.02)"), ("ai_assisted_resource_constrained", C[3], "AI-assisted, resource-capped"),
                          ("ai_assisted", C[2], "AI-assisted"), ("accelerated", C[0], "accelerated institutions (eta = 0.08)")):
        ax.plot(t, arr(d["scenarios"][k]["G"]), color=col, label=lab)
    ax.set_xlabel("Months"); ax.set_ylabel("Adaptation gap (index)")
    ax.legend(loc="upper left", fontsize=8.5); ax.set_title("The adaptation gap under exponential transformation")
    note(ax, "Conceptual indices, not measurements; T grows 3%/month. Source: results/e12/adaptation.json")
    finish(fig, "F16", "Societal adaptation", "Institutional responsiveness, not the technology path alone, determines the size of the gap.",
           "illustrative", ["results/e12/adaptation.json"])


# ----------------------------------------------------------------------------- F17 summary of baselines
def f17():
    d = load("e14", "frameworks")
    fws = d["frameworks"]; keys = ["B1", "B2", "B3", "B4"]
    labels = ["B1", "B2", "B3", "B4"]
    fig, axes = plt.subplots(1, 3, figsize=(11, 4.0))
    vals = [[fws[k]["abs_rel_gap_final_mean"] for k in keys], [fws[k]["H_final_mean"] for k in keys], [fws[k]["adapt_gap_max_mean"] for k in keys]]
    titles = ["Final |relative gap|", "Final HHI (floor 0.5)", "Peak of mean adaptation gap"]
    for ax, v, ttl in zip(axes, vals, titles):
        base = 0.5 if ttl.startswith("Final HHI") else 0.0
        ax.bar(range(4), np.array(v) - base, bottom=base, color=C[0], width=0.6)
        ax.set_xticks(range(4), labels, fontsize=10); ax.set_title(ttl)
        for i, x in enumerate(v):
            ax.text(i, x, f"{x:.2f}" if x < 10 else f"{x:.0f}", ha="center", va="bottom", fontsize=8.5, color=TEXT)
    axes[1].set_ylim(0.5, 1.0); axes[1].axhline(0.5, color=TEXT2, lw=1)
    note(axes[0], "B1 terminal race, B2 continuous competition, B3 recursive ecosystem, B4 constrained recursive ecosystem. Means over 200 seeds, shared parameters. Illustrative. Source: results/e14/frameworks.json")
    finish(fig, "F17", "Summary comparison of the four baselines", "Signatures that distinguish the frameworks under identical base assumptions.",
           "illustrative", ["results/e14/frameworks.json"])


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT / "src"))
    for f in (f01, f02, f03, f04, f05, f06, f07, f08, f09, f10, f11, f12, f13, f14, f15, f16, f17):
        f()
    pub = ROOT / "publication"; pub.mkdir(exist_ok=True)
    (pub / "figure-manifest.json").write_text(json.dumps(MANIFEST, indent=2))
    print(f"wrote {len(MANIFEST)} figures")
