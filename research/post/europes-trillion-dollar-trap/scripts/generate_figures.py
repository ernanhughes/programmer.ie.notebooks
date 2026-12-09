"""Generate every figure for 'Europe's Energy Trap' from the shared models.

    python research/europe-energy/scripts/generate_figures.py [--out DIR]

Writes SVGs to static/images/post/europes-trillion-dollar-trap/ and the scenario tables to outputs/.
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG))
sys.path.insert(0, str(HERE))

from figstyle import (ADD, ADD_LIGHT, ADV, BASE, CN, COOP, GRID, INK, INK2, INK3, NEUTRAL, US, Svg,  # noqa: E402
                      footer, header, new, plt, save)
from models import accounting, energy_model, investment_model  # noqa: E402
from models.common import OUTPUTS, assumptions  # noqa: E402
from models.growth_model import (END, MILESTONES, START, YEARS, cagr, doubling_rates, historical_eu_growth,  # noqa: E402
                                 run_all, summary, uplift_sensitivity)

DEFAULT_OUT = PKG.parents[1] / "static" / "images" / "post" / "europes-trillion-dollar-trap"
A = assumptions()
RES = run_all()
YRS = np.array(YEARS)


def arr(path):
    return np.array([path[y] for y in YEARS]) / 1000  # $tn


def endlabel(ax, x, y, s, color, dy=0, size=10, weight="bold"):
    ax.annotate(s, (x, y), xytext=(6, dy), textcoords="offset points", va="center", fontsize=size, color=color, fontweight=weight)


# ---------------------------------------------------------------------------------------------------------- 01
def fig01(out):
    rows = {r["key"]: r for r in accounting.ledger()}
    fig = plt.figure(figsize=(8.6, 6.4))
    header(fig, "Europe's annual economic commitments", "Five different accounting measures, shown side by side, never summed (EUR billion a year)")
    groups = [
        ("External flows · EU27 · 2025", [("china", BASE, ""), ("energy", BASE, ""), ("software", BASE, "//")]),
        ("Defence · 30 European NATO Allies · at 2025 GDP", [("nato_now", US, ""), ("nato_add", ADV, "//"), ("nato_total", ADV, "//")]),
        ("Investment requirements · EU27", [("draghi", ADD, "//"), ("ecb", ADD, "//")]),
    ]
    tags = {"china": "Net balance · observed", "energy": "Gross imports · observed", "software": "Gross purchases · consultancy estimate",
            "nato_now": "Public spending · 2025 estimate", "nato_add": "Target 2035 · up to 1.5pp may be relabelled",
            "nato_total": "Target 2035 · total envelope", "draghi": "Draghi · midpoint of 750-800", "ecb": "ECB · avg 2025-31 · incl. defence"}
    top, h = 0.83, 0.205
    for gi, (gt, items) in enumerate(groups):
        n = len(items)
        ax = fig.add_axes([0.40, top - h * n / 3 * 1.0, 0.50, h * n / 3 * 0.92])
        vals = [rows[k]["bn"] for k, _, _ in items]
        ypos = np.arange(n)[::-1]
        for yv, (k, c, hatch), v in zip(ypos, items, vals):
            ax.barh(yv, v, color=c if not hatch else "white", edgecolor=c, hatch=hatch, linewidth=1.6, height=0.62)
            ax.text(v + 15, yv, f"€{v:,.0f}bn", va="center", fontsize=10.5, color=INK, fontweight="bold")
        ax.set_yticks(ypos, [f"{rows[k]['label']}\n{tags[k]}" for k, _, _ in items], fontsize=9.3)
        ax.set_xlim(0, 1400)
        ax.grid(axis="y", visible=False)
        ax.set_title(gt, fontsize=10.5, color=INK2, loc="left", x=-0.78, pad=4)
        if gi < 2:
            ax.set_xticklabels([])
        else:
            ax.set_xlabel("EUR billion a year")
        top -= h * n / 3 + 0.06
    footer(fig, "Eurostat (2026); Asterès for Cigref (2025); NATO (2025-26); IMF WEO GDP; Draghi (2024); ECB Blog (2025). Author's ledger model.",
           "Solid = observed 2025; hatched = estimate or target. Different geographies and categories: do not add.")
    return save(fig, out, "europe-economic-commitments.svg", "Europe's annual economic commitments",
                "Horizontal bars comparing the EU's China goods deficit, energy imports and US software purchases with European NATO defence envelopes and EU investment requirements. The additional NATO envelope of about 626 billion euros a year is larger than any single external flow.")


# ---------------------------------------------------------------------------------------------------------- 02
def fig02(out):
    rows = {r["key"]: r for r in accounting.ledger()}
    keys = [("china", BASE, "Observed"), ("energy", BASE, "Observed"), ("software", BASE, "Estimate"),
            ("nato_core_add", ADV, "Target"), ("nato_add", ADV, "Target"), ("nato_total", ADV, "Target")]
    fig, ax = new(8.4, 5.4)
    fig.subplots_adjust(left=0.40, right=0.92, top=0.80, bottom=0.2)
    header(fig, "The daily economic ledger", "Euros per day; the full NATO target adds about €1.7 billion a day at today's GDP")
    y = np.arange(len(keys))[::-1]
    for yy, (k, c, st) in zip(y, keys):
        v = rows[k]["per_day_bn"]
        hatch = "//" if st != "Observed" else ""
        ax.barh(yy, v, color=c if not hatch else "white", edgecolor=c, hatch=hatch, linewidth=1.6, height=0.6)
        ax.text(v + 0.04, yy, f"€{v:.2f}bn/day  ·  {st}", va="center", fontsize=10, color=INK)
    ax.set_yticks(y, [rows[k]["label"] for k, _, _ in keys], fontsize=9.8)
    ax.set_xlim(0, 4.4)
    ax.set_xlabel("EUR billion per day")
    ax.grid(axis="y", visible=False)
    footer(fig, "Annual amounts ÷ 365. Eurostat; Asterès; NATO targets applied to IMF 2025 GDP of the 30 European Allies.",
           "Solid = observed 2025; hatched = estimate or 2035 target.")
    return save(fig, out, "europe-daily-economic-ledger.svg", "The daily economic ledger",
                "Bars showing daily equivalents: China deficit 0.99 billion euros a day, energy imports 0.92, US software 0.72, additional core defence 0.76, additional NATO envelope 1.72 and the total 5 percent envelope 3.18 billion euros a day.")


# ---------------------------------------------------------------------------------------------------------- 03
def fig03(out):
    inv, d = A["investment_needs"], A["defence"]
    rows = {r["key"]: r for r in accounting.ledger()}
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 5.2), gridspec_kw={"width_ratios": [1.05, 1]})
    fig.subplots_adjust(left=0.07, right=0.95, top=0.76, bottom=0.24, wspace=0.45)
    header(fig, "Competing investment priorities", "Separate estimates with different scopes; bars in different panels are not additive")
    ax = axes[0]
    labels = ["ECB\ntotal need\n2025-31", "ECB\npublic\nshare", "ECB extra\npublic\ndefence", "Draghi\nadditional\n(2024)"]
    vals = [inv["ecb_strategic_additional_bn_eur"]["value"], inv["ecb_public_need_bn_eur"]["value"],
            d["ecb_additional_public_defence_bn_eur"]["value"], 775]
    cols = [ADD, ADD, ADV, ADD]
    x = np.arange(4)
    b = ax.bar(x, vals, color=cols, width=0.62)
    ax.errorbar([3], [775], yerr=[[25], [25]], color=INK, capsize=5, lw=1.4)
    for xi, v in zip(x, vals):
        ax.text(xi, v + 35, f"€{v:,.0f}bn", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks(x, labels, fontsize=8.6)
    ax.set_ylim(0, 1400)
    ax.set_title("EU27 requirements, EUR bn a year", fontsize=10.5)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    labels = ["Today at 2.3%", "Core 3.5%", "Total 5%"]
    vals = [rows["nato_now"]["bn"], accounting.defence_envelope(rows["nato_now"]["denom_bn"])["target_core_bn"], rows["nato_total"]["bn"]]
    ax.bar(np.arange(3), vals, color=[US, ADV, ADV], width=0.62)
    ax.bar([2], [vals[2] - vals[1]], bottom=[vals[1]], color="white", edgecolor=ADV, hatch="//", width=0.62)
    for xi, v in enumerate(vals):
        ax.text(xi, v + 35, f"€{v:,.0f}bn", ha="center", fontsize=10, fontweight="bold")
    ax.text(2.42, vals[1] + (vals[2] - vals[1]) / 2, "wider 1.5%\n(may include\nexisting items)", fontsize=8.2, color=INK2, va="center")
    ax.set_xticks(np.arange(3), labels, fontsize=9)
    ax.set_ylim(0, 1400)
    ax.set_xlim(-0.6, 3.2)
    ax.set_title("European NATO envelope, EUR bn a year", fontsize=10.5)
    ax.grid(axis="x", visible=False)
    footer(fig, "ECB Blog, 25 Jul 2025 (Bouabdallah et al.); Draghi report (2024): €750-800bn = 4.4-4.7% of 2023 EU GDP; NATO Hague Declaration; IMF 2025 GDP.",
           "ECB: EU-only. NATO: 30 European Allies.")
    return save(fig, out, "europe-competing-investment-priorities.svg", "Competing investment priorities",
                "Left panel: ECB estimate of 1.2 trillion euros a year in additional strategic spending, 510 billion of it public, 320 billion of that for defence, and the Draghi report's 750 to 800 billion. Right panel: the European NATO defence envelope rising from 534 billion euros at 2.3 percent to 812 billion at 3.5 percent and 1.16 trillion at 5 percent.")


# ---------------------------------------------------------------------------------------------------------- 04
def fig04(out):
    t = energy_model.tot_decomposition()
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 5.0), gridspec_kw={"width_ratios": [1.1, 1]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.75, bottom=0.2, wspace=0.42)
    header(fig, "The cost of an imported energy shock", "Euro area, Q3 2021 to Q3 2022: purchasing power transferred abroad, % of GDP")
    ax = axes[0]
    ax.bar([0], [t["total"]], color=ADV, width=0.55)
    ax.bar([1.1], [t["income"]], color=ADV, alpha=0.75, width=0.55)
    ax.bar([1.1], [t["expenditure"]], bottom=[t["income"]], color="white", edgecolor=ADV, hatch="//", width=0.55)
    ax.text(0, t["total"] + 0.07, f"{t['total']} pp", ha="center", fontweight="bold")
    ax.text(1.42, t["income"] / 2, f"Lower income\n{t['income']} pp", va="center", fontsize=9.5)
    ax.text(1.42, t["income"] + t["expenditure"] / 2, f"Higher spending\n{t['expenditure']} pp", va="center", fontsize=9.5)
    ax.set_xticks([0, 1.1], ["Terms-of-trade\nloss", "Decomposition"])
    ax.set_xlim(-0.5, 2.4)
    ax.set_ylim(0, 3)
    ax.set_ylabel("percentage points of GDP")
    ax.set_title("Income transferred to energy exporters", fontsize=10.5)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    lab = ["Production network:\ndirect", "Production network:\nwith indirect", "Structural VAR"]
    vals = [t["pn_direct"], t["pn_total"], t["svar"]]
    ax.barh(np.arange(3)[::-1], vals, color=ADV, height=0.55)
    for yy, v in zip(np.arange(3)[::-1], vals):
        ax.text(v - 0.05, yy, f"{v}%", va="center", ha="right", fontsize=10, fontweight="bold")
    ax.set_yticks(np.arange(3)[::-1], lab, fontsize=9)
    ax.set_xlim(-2.0, 0)
    ax.set_title("Estimated effect on GDP (models)", fontsize=10.5)
    ax.grid(axis="y", visible=False)
    footer(fig, "Battistini, Bobasu & Gareis, ECB Economic Bulletin 2/2023, Box 'Who foots the bill?'",
           "Bottom-quintile households spend 12% of income on energy vs 4% at the top.")
    return save(fig, out, "europe-energy-shock-income-loss.svg", "The cost of an imported energy shock",
                "ECB estimate that the 2021-22 energy terms-of-trade shock cost the euro area 2.4 percentage points of GDP, made up of 1.7 points of lower income and 0.7 points of higher expenditure; model estimates of the GDP impact range from minus 0.6 to minus 1.5 percent.")


# ---------------------------------------------------------------------------------------------------------- 05
def fig05(out):
    s = energy_model.aeap_share_of_gdp()
    fig, ax = new(8.0, 4.8)
    fig.subplots_adjust(left=0.1, right=0.96, top=0.76, bottom=0.2)
    header(fig, "The potential energy dividend", "European Commission estimate of annual energy-cost savings from the Affordable Energy Action Plan")
    yrs = list(s)
    vals = [s[y]["bn"] for y in yrs]
    ax.bar(range(3), vals, color=[ADD_LIGHT, ADD, ADD], edgecolor=ADD, width=0.55)
    for i, y in enumerate(yrs):
        ax.text(i, vals[i] + 7, f"€{vals[i]}bn\n≈{s[y]['pct_2025_gdp']:.1f}% of 2025 EU GDP", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks(range(3), [f"{y}" for y in yrs])
    ax.set_ylim(0, 330)
    ax.set_ylabel("EUR billion a year")
    ax.grid(axis="x", visible=False)
    footer(fig, "European Commission, Action Plan for Affordable Energy, COM(2025) 79, 26 Feb 2025; GDP: Eurostat.",
           "Cost savings to consumers and industry if fully implemented; not a GDP forecast.")
    return save(fig, out, "europe-affordable-energy-dividend.svg", "The potential energy dividend",
                "Bars showing the Commission's estimated annual energy savings of 45 billion euros in 2025, 130 billion by 2030 and 260 billion by 2040, roughly 0.2, 0.7 and 1.4 percent of 2025 EU GDP.")


# ---------------------------------------------------------------------------------------------------------- 06
def fig06(out):
    c = A["cooperation"]
    s = Svg(900, 600, "Lisbon to Vladivostok: economic complementarity",
            "Conceptual diagram contrasting European engineering, manufacturing and capital with Russian energy, minerals and science, with an evidence panel from the 2016-17 ifo study. Proposed links are drawn dashed and are not existing infrastructure.")
    s.text(24, 38, "Lisbon to Vladivostok: complementary economies", 21, INK, "bold")
    s.text(24, 62, "Conceptual. Solid boxes: existing capabilities. Dashed arrows: the article's proposed architecture, not existing infrastructure.", 12, INK2)
    s.rect(24, 86, 300, 270, "#eef3fa", BASE)
    s.text(40, 114, "Europe (EU27 + UK + EFTA)", 15, BASE, "bold")
    s.lines(40, 142, ["• Engineering and machine building", "• Automotive, aerospace, chemicals", "• Industrial automation expertise", "• Deep capital markets and savings",
                      "• Research universities", "• Large high-income consumer market", "• High delivered energy costs", "• Few domestic fossil resources"], 12.5, INK, 24)
    s.rect(576, 86, 300, 270, "#f3eefb", CN)
    s.text(592, 114, "Russia", 15, CN, "bold")
    s.lines(592, 142, ["• Very large gas, oil and coal reserves", "• Nuclear and hydro generation", "• Metals and critical minerals", "• Scientific and engineering workforce",
                       "• Space and nuclear technology", "• Weak private investment climate", "• Sanctions, war and security risk", "• Concentrated state ownership"], 12.5, INK, 24)
    s.rect(336, 120, 228, 200, "#ffffff", COOP, dash="6 4")
    s.text(450, 146, "Proposed (hypothesis)", 13, COOP, "bold", "middle")
    s.lines(450, 172, ["Industry sited near cheap energy", "Joint generation and grids", "Shared AI and computing", "Robotics and autonomous plants",
                       "Cross-border investment", "Products, not raw fuel, move west"], 11.5, INK, 22, anchor="middle")
    s.arrow(326, 220, 334, 220, COOP, 2, "5 4")
    s.arrow(574, 220, 566, 220, COOP, 2, "5 4")
    s.rect(24, 376, 852, 170, "#fafbfc", INK3)
    s.text(40, 402, "Evidence: Felbermayr, Aichele & Gröschl (ifo, for Bertelsmann Stiftung, 2016-17), deep EU-Eurasian Economic Union free trade", 13, INK, "bold")
    s.lines(40, 430, [f"Russian exports to the EU: about +{c['ifo_russia_exports_to_eu_pct']['value']}%  ·  EU exports to the EEU: about +{c['ifo_eu_exports_to_eeu_pct']['value']}% (Germany +{c['ifo_germany_exports_to_eeu_pct']['value']}%)",
                      f"Long-run real income: Russia +{c['ifo_deep_russia_real_income_pct']['value']}% (≈€{c['ifo_russia_eur_per_capita']['value']} per person a year), Belarus +{c['ifo_belarus_deep_pct']['value']}%, Kazakhstan +{c['ifo_kazakhstan_deep_pct']['value']}%,",
                      f"EU +{c['ifo_deep_eu_real_income_pct']['value']}%, Germany +{c['ifo_germany_real_income_pct']['value']}% (≈€{c['ifo_germany_eur_per_capita']['value']} per person); Ukraine {c['ifo_ukraine_deep_pct']['value']}% if left outside the agreement.",
                      "Levels reached in a long-run equilibrium, not annual growth rates. 2011 data; predates the 2022 invasion; models trade only."], 12, INK, 24)
    s.text(40, 530, "The article's industrial and technological partnership goes beyond anything the study modelled; its effects are hypotheses.", 12, ADV, italic=True)
    s.text(24, 584, "Source: ifo Forschungsbericht 79 (2017); Bertelsmann Stiftung focus paper (2016), Tables 1, 2 and 5. Diagram: author.", 11, INK2)
    return s.write(out / "lisbon-to-vladivostok-economic-integration.svg")


# ---------------------------------------------------------------------------------------------------------- 07
def fig07(out):
    fr = A["energy_frontier"]
    order = ["Russia", "Canada", "France", "Norway", "Iceland", "Greenland", "Sweden", "Finland", "Scotland", "Ireland", "Iberia", "North Africa"]
    fig, ax = new(8.8, 7.0)
    fig.subplots_adjust(left=0.14, right=0.58, top=0.85, bottom=0.16)
    header(fig, "Europe's alternative energy frontier", "Verified electricity generation (TWh a year). Hatched: quantified prospective development. Text: qualitative only.")
    y = np.arange(len(order))[::-1]
    for yy, k in zip(y, order):
        e = fr[k]
        ex = e.get("existing_twh")
        pr = e.get("prospective_twh")
        if ex:
            ax.barh(yy, ex, color=CN if k == "Russia" else BASE, height=0.6)
            lab = f"{ex:,.0f}, {e['year'] if isinstance(e['year'], int) else 'latest'}" + {"France": " (nuclear)", "Russia": " (UES)"}.get(k, "")
            ax.text(ex - 15, yy, lab, va="center", ha="right", fontsize=8.6, color="white") if ex > 500 else ax.text(ex + 15, yy, lab, va="center", fontsize=8.6, color=INK)
        if pr:
            ax.barh(yy, pr, left=ex or 0, color="white", edgecolor=ADD, hatch="//", height=0.6)
            ax.text((ex or 0) + pr + 15, yy - (0.0 if not ex else 0.38), f"+{pr:g} TWh prospective", va="center", fontsize=8.3, color=ADD)
        if not ex and not pr:
            ax.text(8, yy, "no verified figure used", va="center", fontsize=8.3, color=INK3, style="italic")
        ax.annotate(e["qualitative"].replace("; ", ";\n"), (1.03, yy), xycoords=("axes fraction", "data"), va="center", fontsize=8.6, color=INK2, annotation_clip=False)
    ax.set_yticks(y, order, fontsize=10)
    ax.set_xlim(0, 1500)
    ax.set_xlabel("TWh a year (latest verified year)")
    ax.grid(axis="y", visible=False)
    footer(fig, "Orkustofnun; Statistics Norway 2025; EDF 2025 (France nuclear, net export 92.3 TWh); Statistics Canada 2024; Russian System Operator 2025 (UES); Greenland tenders via press.",
           "Generation is not spare capacity: little of it is available to new industry without new build.")
    return save(fig, out, "europe-alternative-energy-frontier.svg", "Europe's alternative energy frontier",
                "Horizontal bars of verified electricity generation: Russia about 1,166 TWh, Canada 622, French nuclear 373, Norway 162, Iceland 20, with prospective additions of about 30 TWh in Iceland and 9.5 TWh from two tendered Greenland hydro sites. Other regions are described qualitatively.")


# ---------------------------------------------------------------------------------------------------------- 08
def fig08(out):
    s = Svg(900, 520, "Manufacturing where the energy is",
            "Two flow diagrams. Traditional: energy extraction, long-distance transport, expensive delivered energy, historical industrial centre. Alternative: generation and energy-intensive production co-located, with higher-value products transported to markets.")
    s.text(24, 38, "Manufacturing where the energy is", 21, INK, "bold")
    s.text(24, 62, "Two industrial architectures. The alternative is not always cheaper: it trades energy cost against capital, labour and logistics.", 12, INK2)

    def chain(y, labels, color, fill):
        x, w = 24, 196
        for i, lab in enumerate(labels):
            s.rect(x, y, w, 70, fill, color)
            s.lines(x + w / 2, y + 30, lab, 12.5, INK, 17, anchor="middle")
            if i < len(labels) - 1:
                s.arrow(x + w + 2, y + 35, x + w + 24, y + 35)
            x += w + 26
    s.text(24, 104, "Traditional model", 14, BASE, "bold")
    chain(116, [["Energy extraction", "(gas field, mine)"], ["Long-distance", "pipeline / LNG / grid"], ["Expensive delivered", "energy + losses"], ["Historical industrial", "centre"]], BASE, "#eef3fa")
    s.text(24, 236, "Alternative model", 14, ADD, "bold")
    chain(248, [["Generation at source", "(hydro, nuclear, gas)"], ["Energy-intensive", "production on site"], ["Ship higher-value", "products, not fuel"], ["Markets and", "downstream clusters"]], ADD, "#e8f6f3")
    s.rect(24, 350, 852, 140, "#fafbfc", INK3)
    s.text(40, 376, "What decides the trade-off", 13, INK, "bold")
    s.lines(40, 402, ["+ Energy: lower delivered price, fewer transmission losses, firm power", "+ Products are denser in value than the fuel they embody",
                      "− Capital: new plant, housing, ports and grids in remote places", "− Labour and skills may not be there; clusters take decades"], 12, INK, 20)
    s.lines(470, 402, ["− Supply chains: suppliers and customers stay near old centres", "− Political and consent risk at the energy source",
                       "≈ Automation reduces the labour constraint, not the capital one", "Test: full delivered cost of the finished product"], 12, INK, 20)
    s.text(24, 512, "Diagram: author. Conceptual; not drawn to scale.", 11, INK2)
    return s.write(out / "manufacturing-where-the-energy-is.svg")


# ---------------------------------------------------------------------------------------------------------- 09
def fig09(out):
    stages = ["Conventional\nlabour-intensive", "AI-assisted", "Highly\nautomated", "Predominantly\nautonomous"]
    comp = {"Labour": [45, 34, 18, 8], "Materials": [30, 30, 30, 30], "Capital and robotics": [15, 21, 30, 36],
            "Energy": [7, 8, 11, 12], "Computing and software": [3, 7, 11, 14]}
    cols = {"Labour": NEUTRAL, "Materials": "#c9ced6", "Capital and robotics": BASE, "Energy": ADV, "Computing and software": ADD}
    fig, ax = new(8.4, 5.4)
    fig.subplots_adjust(left=0.09, right=0.7, top=0.8, bottom=0.2)
    header(fig, "The autonomous economy: a changing cost structure", "ILLUSTRATIVE shares of unit production cost (%), not measured data")
    bottom = np.zeros(4)
    for k, v in comp.items():
        ax.bar(range(4), v, bottom=bottom, color=cols[k], width=0.62, edgecolor="white", linewidth=2, label=k)
        for i, vv in enumerate(v):
            if vv >= 7:
                ax.text(i, bottom[i] + vv / 2, f"{vv}", ha="center", va="center", fontsize=9, color="white" if k not in ("Materials",) else INK)
        bottom += v
    ax.set_xticks(range(4), stages, fontsize=9.5)
    ax.set_ylim(0, 100)
    ax.set_ylabel("share of unit cost, %")
    ax.legend(loc="center left", bbox_to_anchor=(1.02, 0.5), fontsize=9.5)
    ax.grid(axis="x", visible=False)
    footer(fig, "Author's illustration.", "A rising energy SHARE can coincide with lower energy USE per unit: automation does not necessarily raise total energy demand.")
    return save(fig, out, "autonomous-economy-cost-structure.svg", "The autonomous economy: a changing cost structure",
                "Illustrative stacked bars: as production moves from labour-intensive to autonomous, labour's cost share falls from 45 to 8 percent while capital, robotics, computing and energy shares rise. Shares are illustrative.")


# ---------------------------------------------------------------------------------------------------------- 10
def fig10(out):
    ai = A["ai"]
    fig, axes = plt.subplots(1, 3, figsize=(9.6, 4.9))
    fig.subplots_adjust(left=0.06, right=0.98, top=0.74, bottom=0.24, wspace=0.45)
    header(fig, "The AI and robotics investment gap", "Three different measures; each panel has its own unit")
    regions = ["United States", "Europe", "China"]
    colors = [US, BASE, CN]
    ax = axes[0]
    v = [ai["ai_index_private_investment_bn_usd_2025"]["value"][r] for r in regions]
    ax.bar(range(3), v, color=colors, width=0.6)
    for i, x in enumerate(v):
        ax.text(i, x + 6, f"${x:.1f}bn", ha="center", fontsize=9.5, fontweight="bold")
    ax.set_xticks(range(3), ["US", "Europe", "China"])
    ax.set_title("Private AI investment, 2025\n($bn; excludes state funds)", fontsize=10)
    ax.set_ylim(0, 330)
    ax = axes[1]
    m = ai["ai_index_notable_models_2025"]["value"]
    ax.bar([0, 2], [m["United States"], m["China"]], color=[US, CN], width=0.6)
    ax.text(0, m["United States"] + 1, str(m["United States"]), ha="center", fontweight="bold")
    ax.text(2, m["China"] + 1, str(m["China"]), ha="center", fontweight="bold")
    ax.text(1, 3, "single\ndigits\n(not\nverified)", ha="center", fontsize=8, color=INK2)
    ax.set_xticks(range(3), ["US", "Europe", "China"])
    ax.set_title("Notable AI models, 2025\n(count)", fontsize=10)
    ax.set_ylim(0, 60)
    ax = axes[2]
    r = ai["ifr_installations_2024"]["value"]
    vals = [r["United States (derived)"], r["European Union"], r["China"]]
    ax.bar(range(3), np.array(vals) / 1000, color=colors, width=0.6)
    for i, x in enumerate(vals):
        ax.text(i, x / 1000 + 6, f"{x/1000:.0f}k", ha="center", fontsize=9.5, fontweight="bold")
    ax.set_xticks(range(3), ["US*", "EU", "China"])
    ax.set_title("Industrial robots installed, 2024\n(thousand units)", fontsize=10)
    ax.set_ylim(0, 340)
    for a in axes:
        a.grid(axis="x", visible=False)
    footer(fig, "Stanford HAI AI Index 2026 (investment, notable models); IFR World Robotics 2025.",
           "*US derived: 68% of the Americas' 50,100 units. Comparable compute data not available.")
    return save(fig, out, "ai-robotics-investment-gap.svg", "The AI and robotics investment gap",
                "Three panels: US private AI investment of 285.9 billion dollars in 2025 against 20.9 billion in Europe and 12.4 billion in China; 50 notable AI models from the US and 30 from China; and 295,000 industrial robots installed in China in 2024 against 67,800 in the EU and about 34,000 in the US.")


# ---------------------------------------------------------------------------------------------------------- 11
def fig11(out):
    ai = A["ai"]
    v = ai["mckinsey_value_2030_tn_usd"]["value"]
    h = ai["mckinsey_automatable_hours_pct"]["value"]
    fig, axes = plt.subplots(1, 2, figsize=(9.0, 4.9), gridspec_kw={"width_ratios": [1, 1.1]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.74, bottom=0.22, wspace=0.4)
    header(fig, "The cost of technological delay", "Potential value of automatable work by 2030, ten European economies (McKinsey), and a conservative IMF benchmark")
    ax = axes[0]
    ax.bar([0, 1], [v["gradual"], v["midpoint"]], color=[NEUTRAL, ADD], width=0.55)
    for i, x in enumerate([v["gradual"], v["midpoint"]]):
        ax.text(i, x + 0.05, f"${x}tn", ha="center", fontweight="bold")
    ax.text(0.5, 2.3, f"speed of adoption\nworth ${v['midpoint']-v['gradual']:.1f}tn", ha="center", fontsize=9, color=INK2)
    ax.set_xticks([0, 1], ["Gradual\nadoption", "Midpoint\nadoption"])
    ax.set_ylim(0, 2.6)
    ax.set_title("Value of automatable hours, nominal $tn\n(organisation level; NOT a GDP increase)", fontsize=9.6)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    ax.axis("off")
    ax.text(0, 0.95, "Technically automatable work hours", fontsize=10.5, fontweight="bold", transform=ax.transAxes)
    ax.text(0, 0.84, f"{h['total']}% of hours: {h['agents']}% by AI agents, {h['robots']}% by robots", fontsize=10, transform=ax.transAxes)
    ax.text(0, 0.76, "Feasibility, not a forecast of adoption or job loss.", fontsize=9, color=INK2, transform=ax.transAxes)
    ax.text(0, 0.58, "IMF conservative benchmark (31 countries)", fontsize=10.5, fontweight="bold", transform=ax.transAxes)
    ax.text(0, 0.47, f"≈{ai['imf_tfp_gain_5y_pct']['value']:.0f}% higher TFP after five years", fontsize=10, transform=ax.transAxes)
    ax.text(0, 0.39, f"Regulation can cut the gain by over {ai['imf_regulation_reduction_pct']['value']}%", fontsize=10, transform=ax.transAxes)
    ax.text(0, 0.31, "if AI exposure is halved in affected tasks.", fontsize=10, transform=ax.transAxes)
    ax.text(0, 0.13, "The gap between these two framings is the\ncentral uncertainty in every AI scenario below.", fontsize=9.5, color=ADV, style="italic", transform=ax.transAxes)
    footer(fig, "McKinsey Global Institute, 'Agents, robots, and us', 12 May 2026; Misch, Park, Pizzinelli & Sher, IMF WP/25/67, April 2025.")
    return save(fig, out, "europe-ai-adoption-opportunity.svg", "The cost of technological delay",
                "McKinsey estimates 1.1 trillion dollars of automatable work value by 2030 under gradual adoption and 1.9 trillion under midpoint adoption, a value not equal to GDP growth; the IMF estimates a more modest 1 percent productivity gain over five years.")


# ---------------------------------------------------------------------------------------------------------- 12
def fig12(out):
    hist = historical_eu_growth()
    a, i_, e, b = arr(RES["A"]["gdp"]), arr(RES["I"]["gdp"]), arr(RES["E"]["gdp"]), arr(RES["B"]["gdp"])
    fig, ax = new(8.6, 5.6)
    fig.subplots_adjust(left=0.1, right=0.8, top=0.8, bottom=0.17)
    header(fig, "Europe's economic future: ordinary growth and additional growth", "Wider Europe (EU27 + UK + EFTA), real GDP, constant 2025 US dollars, trillions")
    # historical index back-cast from 2025 using EU real growth
    hy = sorted(hist)
    lvl = [a[0]]
    for y in reversed(hy[1:]):
        lvl.insert(0, lvl[0] / (1 + hist[y] / 100))
    ax.plot(hy, lvl, color=INK, lw=2.2)
    ax.text(2001, lvl[1] + 5.5, "Observed\n(EU growth rates)", fontsize=8.8, color=INK2)
    ax.fill_between(YRS, a, i_, color=ADD, alpha=0.22, lw=0)
    ax.plot(YRS, a, color=BASE, lw=2.4)
    ax.plot(YRS, e, color=ADD, lw=1.6, ls=(0, (4, 3)))
    ax.plot(YRS, i_, color=ADD, lw=2.4, ls="--")
    ax.plot(YRS, b, color=ADV, lw=2.0, ls=":")
    endlabel(ax, END, i_[-1], f"Comprehensive\ntransformation ${i_[-1]:.0f}tn", ADD)
    endlabel(ax, END, e[-1] + 0.6, f"Industrial reform ${e[-1]:.0f}tn", ADD, size=9, weight="normal")
    endlabel(ax, END, a[-1] - 1.5, f"Ordinary growth ${a[-1]:.0f}tn", BASE)
    endlabel(ax, END, b[-1], f"Prolonged\nstagnation ${b[-1]:.0f}tn", ADV)
    ax.text(2047, 58, "Additional annual output\nabove ordinary growth", ha="center", fontsize=10, color="#0b6e60", fontweight="bold")
    ax.annotate("Ordinary growth happens anyway:\n$27tn → $49tn with no reform", (2040, a[15]), xytext=(2003, 52),
                fontsize=9, color=BASE, arrowprops=dict(arrowstyle="->", color=BASE, lw=1))
    ax.axvline(2025, color=INK3, lw=0.8)
    ax.set_xlim(2000, 2075)
    ax.set_ylim(0, 72)
    ax.set_ylabel("$ trillion, 2025 prices")
    footer(fig, "IMF WEO (history and to 2030); 2024 Ageing Report; author's reproducible scenario model (scenarios A, E, I, B).",
           "All trajectories are conditional. The growth uplift has not been empirically established.")
    return save(fig, out, "europe-ordinary-versus-additional-growth.svg", "Europe's economic future: ordinary growth and additional growth",
                f"Line chart from 2000 to 2075. Ordinary growth takes wider Europe from 27 to about {a[-1]:.0f} trillion dollars without reform. A shaded teal area above it, rising to {i_[-1]:.0f} trillion under comprehensive transformation, marks the additional output. A dotted stagnation path ends near {b[-1]:.0f} trillion.")


# ---------------------------------------------------------------------------------------------------------- 13
def fig13(out):
    a, d, e, i_ = (arr(RES[k]["gdp"]) for k in "ADEI")
    us, cn = arr(RES["K"]["gdp"]), arr(RES["L"]["gdp"])
    nus, ncn = arr(RES["N"]["usa"]), arr(RES["N"]["china"])
    de = arr({y: RES["D"]["gdp"][y] * RES["E"]["gdp"][y] / RES["A"]["gdp"][y] for y in YEARS})
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.4), sharey=True)
    fig.subplots_adjust(left=0.08, right=0.8, top=0.77, bottom=0.2, wspace=0.12)
    header(fig, "The fifty-year economic opportunity", "Real GDP, constant 2025 US dollars, trillions; same start-year geography throughout")
    for ax, (u, c, ttl) in zip(axes, [(us, cn, "Central competitor paths"), (nus, ncn, "Strong US and China sensitivity")]):
        ax.plot(YRS, a, color=BASE, lw=2.2)
        ax.plot(YRS, de, color=ADD, lw=1.8, ls=(0, (4, 3)))
        ax.plot(YRS, i_, color=ADD, lw=2.4, ls="--")
        ax.plot(YRS, u, color=US, lw=2.0, ls="-.")
        ax.plot(YRS, c, color=CN, lw=2.0, ls=(0, (1, 1.5)))
        ax.set_title(ttl, fontsize=10.5)
        ax.set_xlim(2025, 2075)
    ax = axes[1]
    for v, lab, col, dy in [(a, "Europe ordinary", BASE, -4), (de, "Europe energy +\nindustrial reform", ADD, 0), (i_, "Europe\ncomprehensive", ADD, 0),
                            (nus, "United States", US, 0), (ncn, "China", CN, 0)]:
        endlabel(ax, END, v[-1], f"{lab} {v[-1]:.0f}", col, dy=dy, size=8.8)
    axes[0].set_ylabel("$ trillion, 2025 prices")
    gA = 100 * cagr(RES["A"]["gdp"]); gI = 100 * cagr(RES["I"]["gdp"]); gU = 100 * cagr(RES["K"]["gdp"]); gC = 100 * cagr(RES["L"]["gdp"])
    axes[0].text(2027, 104, f"Avg growth 2025-75:\nEurope ordinary {gA:.2f}%, comprehensive {gI:.2f}%\nUS {gU:.2f}%, China {gC:.2f}%", fontsize=8.4, color=INK2)
    axes[0].set_ylim(0, 125)
    for v, col in [(us, US), (cn, CN)]:
        axes[0].text(END - 1, v[-1] + 2, f"{v[-1]:.0f}", color=col, fontsize=8.5, ha="right")
    footer(fig, "IMF WEO to 2030, then author's assumptions (scenarios A, D×E, I, K, L, N).",
           "Right panel: US 2.3% and China 3.8/3.0/2.5% after 2030. Conditional scenarios, not forecasts.")
    return save(fig, out, "europe-fifty-year-growth-opportunity.svg", "The fifty-year economic opportunity",
                "Two line-chart panels comparing European scenarios with the United States and China to 2075. With central competitor paths, ordinary Europe ends near 49 trillion dollars, the US near 73 and China near 60; comprehensive European transformation reaches about 68. With strong competitor growth the US and China pull further ahead.")


# ---------------------------------------------------------------------------------------------------------- 14
def fig14(out):
    base = RES["A"]["gdp"]
    series = [("I", "AI and robotics transformation", ADD, "--"), ("E", "Industrial and technology reform", ADD, "-"),
              ("H", "Deep cooperation with\nRussia (Europe's share)", COOP, "-."), ("D", "Energy reform", ADD, ":"),
              ("C", "Adverse energy and geopolitics", ADV, "-"), ("B", "Stagnation and recessions", ADV, "--")]
    fig, ax = new(8.6, 5.6)
    fig.subplots_adjust(left=0.1, right=0.6, top=0.8, bottom=0.16)
    header(fig, "Growth beyond the baseline", "Annual output above (or below) ordinary European growth, $ trillion, constant 2025 prices")
    ax.axhline(0, color=BASE, lw=2.4)
    ends = []
    ax.text(2055, -1.2, "Ordinary growth = 0", color=BASE, fontsize=9, fontweight="bold")
    for k, lab, col, ls in series:
        if k == "H":
            v = np.array([RES["H"]["europe"][y] - base[y] for y in YEARS]) / 1000
        else:
            v = arr(RES[k]["gdp"]) - arr(base)
        ax.plot(YRS, v, color=col, ls=ls, lw=2.2)
        dy = {"D": -4, "H": 12, "E": 0}.get(k, 0)
        endlabel(ax, END, v[-1], f"{lab}  {v[-1]:+.1f}", col, dy=dy, size=8.8, weight="normal")
        ends.append((lab, v[-1]))
    ax.set_xlim(2025, 2075)
    ax.set_ylabel("$ trillion vs ordinary growth")
    footer(fig, "Author's scenario model; parameters in models/scenarios.json (energy: Commission AEAP; reform: Draghi TFP; cooperation: ifo).",
           "Negative values are output below the baseline.")
    return save(fig, out, "europe-additional-gdp-above-baseline.svg", "Growth beyond the baseline",
                "Lines showing each scenario's annual GDP minus the ordinary baseline in 2075: " + "; ".join(f"{lab.replace(chr(10), ' ')} {v:+.1f} trillion dollars" for lab, v in ends) + ".")


# ---------------------------------------------------------------------------------------------------------- 15
def fig15(out):
    cb = arr(RES["_combined_baseline"])
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.3), gridspec_kw={"width_ratios": [1.3, 1]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.76, bottom=0.2, wspace=0.32)
    header(fig, "A like-for-like Europe-Russia comparison", f"Combined wider Europe + Russia, same ${cb[0]:.1f}tn start in every scenario; $ trillion, 2025 prices")
    ax = axes[0]
    ax.plot(YRS, cb, color=BASE, lw=2.4, label="Without deeper integration")
    for k, lab, ls, col in [("G", "Commercial normalisation", ":", COOP), ("H", "Deep energy cooperation", "-.", COOP), ("J", "Comprehensive integration", "--", ADD)]:
        ax.plot(YRS, arr(RES[k]["gdp"]), color=col, ls=ls, lw=2.2, label=lab)
    ax.legend(fontsize=8.8, loc="upper left")
    ax.set_xlim(2025, 2075)
    ax.set_ylabel("$ trillion, 2025 prices")
    ax.set_title("Total output: all paths begin at the same point", fontsize=10.5)
    ax = axes[1]
    ks = ["G", "H", "J"]
    eu = [(RES[k]["europe"][END] - RES[k]["europe_baseline"][END]) / 1000 for k in ks]
    ru = [(RES[k]["russia"][END] - RES[k]["russia_baseline"][END]) / 1000 for k in ks]
    x = np.arange(3)
    ax.bar(x, eu, color=BASE, width=0.6, label="Europe", edgecolor="white", linewidth=1.5)
    ax.bar(x, ru, bottom=eu, color=CN, width=0.6, label="Russia", edgecolor="white", linewidth=1.5)
    for xi, (e_, r_) in enumerate(zip(eu, ru)):
        ax.text(xi, e_ + r_ + 0.4, f"{e_ + r_:.1f}", ha="center", fontweight="bold", fontsize=10)
    ax.set_xticks(x, ["Commercial\nnormalisation", "Deep energy\ncooperation", "Comprehensive\nintegration"], fontsize=8.8)
    ax.set_title("Dividend in 2075 vs combined baseline ($tn)", fontsize=10.5)
    ax.legend(fontsize=9, loc="upper left")
    ax.grid(axis="x", visible=False)
    footer(fig, "IMF WEO; ifo/Bertelsmann (2016-17) for trade effects; author's assumptions for energy, investment and technology channels.",
           "Russia's existing GDP is in every path, so it is never counted as a dividend. Most of the 'comprehensive' gain is Europe's own AI and reform uplift.")
    return save(fig, out, "europe-russia-cooperation-dividend.svg", "A like-for-like Europe-Russia comparison",
                f"Left: four combined Europe-plus-Russia GDP paths from the same starting point. Right: the 2075 dividend over the combined baseline, split between Europe and Russia: about {eu[0]+ru[0]:.1f} trillion dollars for commercial normalisation, {eu[1]+ru[1]:.1f} for deep energy cooperation and {eu[2]+ru[2]:.1f} for comprehensive integration.")


# ---------------------------------------------------------------------------------------------------------- 16
def fig16(out):
    g = cagr(RES["A"]["gdp"])
    dr = doubling_rates(g)
    s = Svg(900, 560, "The mathematics of doubling",
            f"Worked example: doubling today's economy in 50 years needs {100*dr['double_today']:.2f} percent a year, but doubling the ordinary 2075 economy needs {100*dr['double_trajectory']:.2f} percent a year because ordinary growth of {100*g:.2f} percent already multiplies output by {dr['baseline_multiple']:.2f}.")
    s.text(24, 40, "The mathematics of doubling", 21, INK, "bold")
    s.text(24, 66, "GDP after n years = GDP today × (1 + g)ⁿ", 17, INK)
    gdp0 = RES["A"]["gdp"][START] / 1000
    s.rect(24, 92, 410, 190, "#eef3fa", BASE)
    s.text(40, 120, "1. Double today's economy", 15, BASE, "bold")
    s.lines(40, 150, ["(1 + g)⁵⁰ = 2", f"g = 2^(1/50) − 1 = {100*dr['double_today']:.3f}% a year",
                      f"${gdp0:.0f}tn → ${2*gdp0:.0f}tn by 2075"], 14, INK, 28)
    s.text(40, 262, "Ordinary growth alone gets most of the way there.", 12, INK2, italic=True)
    s.rect(466, 92, 410, 190, "#e8f6f3", ADD)
    s.text(482, 120, "2. Double the ordinary trajectory", 15, ADD, "bold")
    s.lines(482, 150, [f"Ordinary growth: {100*g:.2f}% → ×{dr['baseline_multiple']:.2f} by 2075",
                       f"(1 + g)⁵⁰ = 2 × {dr['baseline_multiple']:.2f}",
                       f"g = 2^(1/50) × (1 + {g:.4f}) − 1 = {100*dr['double_trajectory']:.2f}%"], 14, INK, 28)
    s.text(482, 262, f"${dr['baseline_multiple']*gdp0:.0f}tn → ${2*dr['baseline_multiple']*gdp0:.0f}tn: a far harder target.", 12, INK2, italic=True)
    # bars
    x0, y0, H = 90, 500, 170
    vals = [("Today", gdp0, NEUTRAL), ("2075 ordinary", dr["baseline_multiple"] * gdp0, BASE), ("Doubled today", 2 * gdp0, BASE),
            ("Doubled trajectory", 2 * dr["baseline_multiple"] * gdp0, ADD)]
    mx = vals[-1][1]
    for i, (lab, v, col) in enumerate(vals):
        h = H * v / mx
        x = x0 + i * 190
        s.items.append(f'<rect x="{x}" y="{y0-h:.1f}" width="110" height="{h:.1f}" rx="4" fill="{col}"/>')
        s.text(x + 55, y0 - h - 8, f"${v:.0f}tn", 13, INK, "bold", "middle")
        s.text(x + 55, y0 + 20, lab, 12, INK2, anchor="middle")
    s.text(24, 548, f"Wider Europe, constant 2025 dollars. Ordinary growth rate = average of scenario A, 2025-75. Source: IMF WEO; author's model.", 11, INK2)
    return s.write(out / "doubling-europe-economy.svg")


# ---------------------------------------------------------------------------------------------------------- 17
def fig17(out):
    hist = historical_eu_growth()
    a, b, c, e = (arr(RES[k]["gdp"]) for k in "ABCE")
    z = {y: RES["A"]["gdp"][START] for y in YEARS}
    fig, axes = plt.subplots(2, 1, figsize=(8.6, 7.2), gridspec_kw={"height_ratios": [1, 1.6]})
    fig.subplots_adjust(left=0.1, right=0.74, top=0.84, bottom=0.11, hspace=0.42)
    header(fig, "The risk of prolonged stagnation", "Positive long-run growth is not guaranteed; weak years compound")
    ax = axes[0]
    hy = sorted(hist)
    cols = [ADV if hist[y] < 0 else NEUTRAL for y in hy]
    ax.bar(hy, [hist[y] for y in hy], color=cols, width=0.7)
    ax.axhline(0, color=INK3, lw=0.8)
    ax.set_title("Observed EU real GDP growth, 2000-2025 (%)", fontsize=10.5)
    for y in hy:
        if hist[y] < 0:
            ax.text(y, hist[y] - 0.9, f"{hist[y]}", ha="center", fontsize=8, color=ADV)
    ax.set_ylim(-7.5, 8)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    for v, lab, col, ls in [(e, "Structural reform (E)", ADD, "--"), (a, "Ordinary growth (A)", BASE, "-"),
                            (c, "Adverse energy shocks (C)", ADV, "-."), (b, "Stagnation + recessions (B)", ADV, ":")]:
        ax.plot(YRS, v, color=col, ls=ls, lw=2.3)
        endlabel(ax, END, v[-1], f"{lab} ${v[-1]:.0f}tn", col, size=8.8)
    ax.plot(YRS, arr(z), color=INK3, lw=1, ls="--")
    endlabel(ax, END, arr(z)[-1], "No growth at all $27tn", INK3, size=8.5, weight="normal")
    ax.set_xlim(2025, 2075)
    ax.set_title("Conditional paths, wider Europe ($tn, 2025 prices)", fontsize=10.5)
    footer(fig, "IMF WEO (history); author's model. B: zero growth 2026-30, recessions in 2033/2041/2052, trend −0.3pp; C: two ECB-sized −1.5% shocks, trend −0.2pp.",
           "Illustrations, not forecasts.")
    return save(fig, out, "europe-stagnation-and-recession.svg", "The risk of prolonged stagnation",
                f"Top: EU growth 2000-2025 with contractions in 2009, 2012 and 2020. Bottom: conditional paths to 2075; ordinary growth reaches {a[-1]:.0f} trillion dollars, adverse energy shocks {c[-1]:.0f}, stagnation with recessions {b[-1]:.0f}, and structural reform {e[-1]:.0f}.")


# ---------------------------------------------------------------------------------------------------------- 18
def fig18(out):
    p = investment_model.peace_dividend()
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.3), gridspec_kw={"width_ratios": [1, 1.15]})
    fig.subplots_adjust(left=0.08, right=0.97, top=0.75, bottom=0.32, wspace=0.95)
    header(fig, "The peace dividend: a conditional reallocation", "European NATO Allies at 2025 GDP, EUR bn a year. Only with a credible, durable security settlement.")
    ax = axes[0]
    core, wide = p["core_bn"], p["wider_bn"]
    st = p["settlement_bn"]
    ax.bar([0], [core], color=ADV, width=0.55, label="Core defence 3.5%")
    ax.bar([0], [wide], bottom=[core], color="white", edgecolor=ADV, hatch="//", width=0.55, label="Wider security 1.5%")
    ax.bar([1], [st], color=US, width=0.55, label=f"Settlement {p['settlement_pct']:.0f}% (illustrative)")
    ax.bar([1], [p["available_bn"]], bottom=[st], color=ADD, width=0.55, label="Available for civilian use (50%)")
    ax.bar([1], [p["gross_difference_bn"] - p["available_bn"]], bottom=[st + p["available_bn"]], color="white", edgecolor=NEUTRAL, width=0.55, label="Not freed (relabelled or still needed)")
    ax.text(0, core + wide + 20, f"€{core+wide:,.0f}bn", ha="center", fontweight="bold")
    ax.text(1, st / 2, f"€{st:,.0f}bn", ha="center", color="white", fontweight="bold")
    ax.text(1, st + p["available_bn"] / 2, f"€{p['available_bn']:,.0f}bn", ha="center", color="white", fontweight="bold")
    ax.set_xticks([0, 1], ["NATO 5%\ntarget", "Settlement\nscenario"])
    ax.set_ylim(0, 1350)
    ax.legend(fontsize=8, loc="upper left", bbox_to_anchor=(-0.05, -0.17), ncol=2)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    al = p["allocation_bn"]
    ks = list(al)
    ax.barh(np.arange(len(ks))[::-1], [al[k] for k in ks], color=ADD, height=0.55)
    for yy, k in zip(np.arange(len(ks))[::-1], ks):
        ax.text(al[k] + 2, yy, f"€{al[k]:.0f}bn", va="center", fontsize=10, fontweight="bold")
    ax.set_yticks(np.arange(len(ks))[::-1], ks, fontsize=9.5)
    ax.set_xlim(0, 120)
    ax.set_title(f"Illustrative use of €{p['available_bn']:.0f}bn a year", fontsize=10.5)
    ax.grid(axis="y", visible=False)
    footer(fig, "NATO Hague Declaration; IMF 2025 GDP; author's illustrative settlement (3%), availability (50%) and allocation shares.",
           "No reduction is assumed without durable security guarantees and enforceable arrangements.")
    return save(fig, out, "europe-peace-dividend.svg", "The peace dividend: a conditional reallocation",
                f"Left: the 5 percent NATO envelope of about {core+wide:,.0f} billion euros against an illustrative 3 percent settlement scenario, of which about {p['available_bn']:.0f} billion a year is assumed available for civilian use. Right: an illustrative split across energy infrastructure, AI and computing, robotics and research.")


# ---------------------------------------------------------------------------------------------------------- 19
def fig19(out):
    ap = investment_model.allocation_paths()
    fig, axes = plt.subplots(1, 2, figsize=(9.6, 5.2))
    fig.subplots_adjust(left=0.08, right=0.93, top=0.76, bottom=0.2, wspace=0.3)
    header(fig, "Fifty years of cumulative allocation", "European NATO Allies, EUR trillion, constant 2025 prices; GDP grows at the ordinary baseline")
    ax = axes[0]
    sty = {"Baseline 2.3% held": (US, "-"), "NATO 5% by 2035": (ADV, "--"), "Core 3.5% + 1.5% civilian": (ADD, "-.")}
    for k, v in ap["annual"].items():
        ax.plot(YRS, np.array([v[y] for y in YEARS]) / 1000, color=sty[k][0], ls=sty[k][1], lw=2.2, label=k)
    ax.set_title("Annual spending (€tn a year)", fontsize=10.5)
    ax.legend(fontsize=8.5, loc="upper left")
    ax.set_xlim(2025, 2075)
    ax = axes[1]
    for k, v in ap["cumulative"].items():
        vv = np.array([v[y] for y in YEARS]) / 1000
        ax.plot(YRS, vv, color=sty[k][0], ls=sty[k][1], lw=2.2)
        endlabel(ax, END, vv[-1], f"€{vv[-1]:.0f}tn", sty[k][0], size=9)
    for (k, v), col in zip(ap["stocks"].items(), [ADV, ADD]):
        vv = np.array([v[y] for y in YEARS]) / 1000
        ax.fill_between(YRS, 0, vv, color=col, alpha=0.18, lw=0)
    ks = list(ap["stocks"])
    ax.text(2027, 62, f"Shaded: depreciated stock in 2075\nmilitary equipment ≈€{ap['stocks'][ks[0]][END]/1000:.1f}tn (δ=8%)\ncivilian infrastructure ≈€{ap['stocks'][ks[1]][END]/1000:.1f}tn (δ=3.5%)", fontsize=8.3, color=INK2)
    ax.set_title("Cumulative spending, 2026-75 (€tn)", fontsize=10.5)
    ax.set_xlim(2025, 2075)
    footer(fig, "Author's investment model (models/investment_model.py); NATO targets; IMF GDP.",
           "Cumulative spending is not the value of assets. Equipment stock assumes 20% of defence budgets is investment (ESM).")
    return save(fig, out, "europe-cumulative-investment-scenarios.svg", "Fifty years of cumulative allocation",
                "Left: annual defence and security spending under three allocations. Right: cumulative spending 2026-2075 of about 37 trillion euros if 2.3 percent is held, about 77 trillion under the 5 percent target, and about 55 trillion for core defence with the 1.5 percent wider category spent on civilian infrastructure, with depreciated capital stocks shaded.")


# ---------------------------------------------------------------------------------------------------------- 20
def fig20(out):
    s = Svg(900, 560, "The two European futures",
            "Concluding diagram of two proposed causal pathways. Path A: expensive energy, weaker competitiveness, slower investment, technological dependency, weaker relative performance. Path B: affordable energy, productive investment, competitive industry, AI and robotics, higher productivity, stronger performance. Feedback loops connect the ends to the start.")
    s.text(24, 40, "Two European economic futures", 21, INK, "bold")
    s.text(24, 64, "Proposed causal pathways, not established deterministic relationships. Feedback loops (curved arrows) are hypotheses too.", 12, INK2)

    def row(y, labels, color, fill):
        x, w = 24, 148
        for i, lab in enumerate(labels):
            s.rect(x, y, w, 76, fill, color)
            s.lines(x + w / 2, y + 32, lab, 12, INK, 16, anchor="middle")
            if i < len(labels) - 1:
                s.arrow(x + w + 2, y + 38, x + w + 20, y + 38, color)
            x += w + 22
    s.text(24, 104, "Path A · the current trajectory", 14, ADV, "bold")
    row(116, [["Expensive", "energy"], ["Weaker industrial", "competitiveness"], ["Slower", "investment"], ["Growing", "technological", "dependency"], ["Weaker relative", "economic", "performance"]], ADV, "#fcefe8")
    s.path("M 800 196 C 800 236, 98 236, 98 198", ADV, 1.4, "5 4")
    s.text(450, 246, "lower revenue → less to invest in cheaper energy", 11, ADV, anchor="middle", italic=True)
    s.text(24, 292, "Path B · the investigated alternative", 14, ADD, "bold")
    x, w = 24, 124
    labs = [["Affordable", "energy"], ["Productive", "investment"], ["Competitive", "industry"], ["AI and", "robotics"], ["Higher", "productivity"], ["Stronger", "performance"]]
    for i, lab in enumerate(labs):
        s.rect(x, 304, w, 76, "#e8f6f3", ADD)
        s.lines(x + w / 2, 336, lab, 12, INK, 16, anchor="middle")
        if i < 5:
            s.arrow(x + w + 2, 342, x + w + 16, 342, ADD)
        x += w + 18
    s.path("M 800 384 C 800 426, 86 426, 86 386", ADD, 1.4, "5 4")
    s.text(450, 436, "higher income → more to invest in energy and technology", 11, ADD, anchor="middle", italic=True)
    s.rect(24, 456, 852, 74, "#fafbfc", INK3)
    s.lines(40, 480, ["What separates the paths is not resources or talent but allocation: energy prices, where new industry is built,",
                      "how fast AI and robots are adopted, and whether confrontation or cooperation absorbs the next trillion euros."], 12.5, INK, 20)
    s.text(24, 552, "Diagram: author. Summarises the argument of this essay.", 11, INK2)
    return s.write(out / "europe-two-economic-futures.svg")


# ---------------------------------------------------------------------------------------------------------- 21
def fig21(out):
    from models import peace_model
    r = peace_model.run()
    t = peace_model.run(transformation=True)
    sm = peace_model.summary()
    fig, axes = plt.subplots(1, 3, figsize=(10.4, 5.6), gridspec_kw={"width_ratios": [1.25, 1.2, 0.85]})
    fig.subplots_adjust(left=0.06, right=0.98, top=0.76, bottom=0.2, wspace=0.28)
    header(fig, "Peace and partnership: the integrated Europe-Russia scenario",
           "Settlement assumed in 2030. $ trillion a year in 2075, constant 2025 prices. Same combined starting GDP in every path.")
    ax = axes[0]
    parts = [("Avoided shocks", sm["avoided_shocks_2075"], ADV), ("Cheaper energy", sm["channels_2075"]["Cheaper energy"], ADD),
             ("Peace-dividend capital", sm["channels_2075"]["Peace-dividend capital"], COOP),
             ("Russian market", sm["channels_2075"]["Russian market growth"], BASE), ("Trade (ifo)", sm["channels_2075"]["Trade (ifo)"], NEUTRAL)]
    b = 0
    ylab = [2.9, 6.25, 7.05, 7.85, 8.65]
    for (lab, v, c), yl in zip(parts, ylab):
        ax.bar([0], [v / 1000], bottom=[b], color=c, width=0.55, edgecolor="white", linewidth=1.5)
        ax.annotate(f"{lab} {v/1000:.2f}", (0.28, b + v / 2000), xytext=(0.42, yl), fontsize=8.4, color=INK, va="center",
                    arrowprops=dict(arrowstyle="-", color=INK3, lw=0.7))
        b += v / 1000
    ax.text(0, 9.35, f"Europe +{b:.1f}", ha="center", fontweight="bold", fontsize=10)
    ru = sm["russia_gain_2075"] / 1000
    ax.bar([2.3], [ru], color=CN, width=0.55)
    ax.text(2.3, ru + 0.2, f"Russia +{ru:.1f}", ha="center", fontweight="bold", fontsize=10)
    ax.set_xticks([0, 2.3], ["Europe\nvs confrontation", "Russia\nvs baseline"], fontsize=9)
    ax.set_xlim(-0.45, 2.75)
    ax.set_ylim(0, 10)
    ax.set_title("Where the 2075 dividend comes from", fontsize=10.5)
    ax.grid(axis="x", visible=False)
    ax = axes[1]
    for path, lab, col, ls in [(t["europe"], "Peace + AI transformation", ADD, "--"), (r["europe"], "Peace and partnership", COOP, "-"),
                               (r["europe_A"], "Ordinary growth", BASE, "-"), (r["europe_C"], "Confrontation (shocks)", ADV, "-.")]:
        v = arr(path)
        ax.plot(YRS, v, color=col, ls=ls, lw=2.2, label=f"{lab}: {v[-1]:.1f}")
    ax.legend(fontsize=8.2, loc="upper left", bbox_to_anchor=(0, 0.9))
    ax.axhline(sm["doubling_target_2075"] / 1000, color=INK3, ls=":", lw=1.2)
    ax.text(2027, sm["doubling_target_2075"] / 1000 - 4.5, "Doubling ordinary 2075 output (2.61% a year)", fontsize=8, color=INK2)
    ax.set_xlim(2025, 2075)
    ax.set_ylim(20, 102)
    ax.set_title("Wider Europe, $tn", fontsize=10.5)
    ax = axes[2]
    for path, lab, col, ls in [(r["russia"], "Convergence", CN, "-"), (r["russia_base"], "Baseline 1%", NEUTRAL, "--")]:
        v = arr(path)
        ax.plot(YRS, v, color=col, ls=ls, lw=2.2)
        ax.text(2074, v[-1] + (0.3 if lab == "Convergence" else -1.4), f"{lab}: {v[-1]:.1f}", fontsize=8.6, color=col, fontweight="bold", ha="right")
    ax.set_xlim(2025, 2075)
    ax.set_title("Russia, $tn", fontsize=10.5)
    footer(fig, "Author's model (models/peace_model.py): ifo/Bertelsmann trade effect; ECB energy-shock size; peace dividend invested (MPK 12%, efficiency 60%, δ 3.5%, 3-yr lag);",
           "Russia grows at Poland's 2004-24 average (3.78%, IMF) in 2031-60. Avoided shocks = scenario C. Conditional illustration, not a forecast.")
    return save(fig, out, "europe-russia-peace-partnership.svg", "Peace and partnership: the integrated Europe-Russia scenario",
                f"Left: Europe's 2075 gain over a confrontation path, about {b:.1f} trillion dollars, mostly avoided shocks, with cheaper energy, invested peace dividend, Russian market growth and trade; Russia gains about {ru:.1f} trillion. Middle: wider-Europe GDP paths. Right: Russia converging at Poland's historical growth rate.")


FIGS = [fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13, fig14, fig15, fig16, fig17, fig18, fig19, fig20, fig21]


def write_outputs():
    OUTPUTS.mkdir(exist_ok=True)
    rows = summary(RES)
    with open(OUTPUTS / "scenarios.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) + ["additional_2075_europe", "additional_2075_russia"], extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    annual = {k: {str(y): round(RES[k]["gdp"][y], 3) for y in YEARS} for k in "ABCDEFGHIJKL"}
    g = cagr(RES["A"]["gdp"])
    values = {
        "ledger": accounting.ledger(), "context": accounting.context_rows(), "denominators": accounting.denominators(),
        "defence_european_nato": accounting.defence_envelope(accounting.denominators()["european_nato_eur_bn"]),
        "defence_european_nato_ex_tur": accounting.defence_envelope(accounting.denominators()["european_nato_ex_tur_eur_bn"]),
        "scenario_summary": rows, "annual_gdp_usd_bn": annual, "doubling": doubling_rates(g),
        "uplift_sensitivity": uplift_sensitivity(), "peace_dividend": investment_model.peace_dividend(),
        "cumulative_2075_eur_bn": {k: v[END] for k, v in investment_model.allocation_paths()["cumulative"].items()},
        "stocks_2075_eur_bn": {k: v[END] for k, v in investment_model.allocation_paths()["stocks"].items()},
        "aeap": energy_model.aeap_share_of_gdp(), "tot": energy_model.tot_decomposition(),
        "premium": energy_model.industrial_premium_range(), "compute_facility": energy_model.compute_facility(),
        "milestones": MILESTONES,
        "peace_partnership": __import__("models.peace_model", fromlist=["summary"]).summary(),
    }
    (OUTPUTS / "scenarios.json").write_text(json.dumps(values, indent=1, default=float), encoding="utf-8")
    return values


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args(argv)
    args.out.mkdir(parents=True, exist_ok=True)
    write_outputs()
    for f in FIGS:
        p = f(args.out)
        print("wrote", p)


if __name__ == "__main__":
    main()
