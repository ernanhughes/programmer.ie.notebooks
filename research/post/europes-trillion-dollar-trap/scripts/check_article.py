"""Check that the numbers quoted in the article are the numbers the model produces.

    python research/europe-energy/scripts/check_article.py

Each check formats a model value the way the article writes it and asserts that string is in the article.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG))

from models import accounting, energy_model, investment_model  # noqa: E402
from models.growth_model import END, cagr, doubling_rates, run_all, summary, uplift_sensitivity  # noqa: E402

ARTICLE = PKG.parents[1] / "content" / "post" / "europes-trillion-dollar-trap.md"
FIG_DIR = PKG.parents[1] / "static" / "images" / "post" / "europes-trillion-dollar-trap"


def expected_strings() -> list[tuple[str, str]]:
    led = {r["key"]: r for r in accounting.ledger()}
    den = accounting.denominators()
    ex = accounting.defence_envelope(den["european_nato_ex_tur_eur_bn"])
    res = run_all()
    rows = {r["key"]: r for r in summary(res)}
    dr = doubling_rates(cagr(res["A"]["gdp"]))
    up = {u["uplift_pp"]: u for u in uplift_sensitivity()}
    pdv = investment_model.peace_dividend()
    ap = investment_model.allocation_paths()
    prem = energy_model.industrial_premium_range()
    cf = energy_model.compute_facility()
    aeap = energy_model.aeap_share_of_gdp()
    t = lambda x: f"{x/1000:.1f}"  # noqa: E731
    out = [
        ("China per day", f"€{led['china']['per_day_bn']*1000:.0f}m"),
        ("energy per day", f"€{led['energy']['per_day_bn']*1000:.0f}m"),
        ("software per day", f"€{led['software']['per_day_bn']*1000:.0f}m"),
        ("NATO 2.3%", f"€{led['nato_now']['bn']:.0f} billion"),
        ("NATO additional", f"€{led['nato_add']['bn']:.0f}bn"),
        ("NATO additional per day", f"€{led['nato_add']['per_day_bn']:.2f}bn"),
        ("NATO core additional", f"€{led['nato_core_add']['bn']:.0f}bn"),
        ("NATO total", f"€{led['nato_total']['bn']:,.0f}bn"),
        ("NATO total per day", f"€{led['nato_total']['per_day_bn']:.2f}bn"),
        ("European NATO GDP", f"€{den['european_nato_eur_bn']/1000:.1f} trillion"),
        ("ex-Turkiye GDP", f"€{den['european_nato_ex_tur_eur_bn']/1000:.1f} trillion"),
        ("ex-Turkiye additional", f"€{ex['additional_total_bn']:.0f} billion"),
        ("ex-Turkiye per day", f"€{ex['additional_total_per_day_bn']:.2f} billion"),
        ("EU GDP", f"€{den['eu27_eur_bn_eurostat']/1000:.2f} trillion"),
        ("premium", f"€{int(prem['low_bn'] + 0.5)}–{int(prem['high_bn'] + 0.5)} billion"),
        ("premium share", f"{prem['low_pct']:.2f}–{prem['high_pct']:.2f}%"),
        ("compute bills", f"€{cf['bills_m'][0]:.0f} million"),
        ("compute diff", f"€{cf['difference_m']:.0f} million"),
        ("AEAP 2040 share", f"{aeap['2040']['pct_2025_gdp']:.2f}%"),
        ("A 2075", f"${rows['A']['gdp_2075']/1000:.0f} trillion in 2075"),
        ("A avg", f"{rows['A']['avg_growth_pct']:.2f}% a year"),
        ("double today", f"{100*dr['double_today']:.3f}%"),
        ("double trajectory", f"{100*dr['double_trajectory']:.2f}%"),
        ("multiple", f"{dr['baseline_multiple']:.2f}"),
        ("uplift .25", f"${up[0.25]['additional_2075']/1000:.1f} trillion"),
        ("uplift .5", f"${up[0.5]['additional_2075']/1000:.1f} trillion"),
        ("uplift 1", f"${up[1.0]['additional_2075']/1000:.1f} trillion"),
        ("peace available", f"€{pdv['available_bn']:.0f} billion a year"),
        ("peace gross", f"€{pdv['gross_difference_bn']:.0f} billion"),
        ("cum 2.3", f"€{ap['cumulative']['Baseline 2.3% held'][END]/1000:.0f} trillion"),
        ("cum 5", f"€{ap['cumulative']['NATO 5% by 2035'][END]/1000:.0f} trillion"),
        ("cum core", f"€{ap['cumulative']['Core 3.5% + 1.5% civilian'][END]/1000:.0f} trillion"),
        ("US 2075", f"${rows['K']['gdp_2075']/1000:.0f} trillion"),
        ("China 2075", f"${rows['L']['gdp_2075']/1000:.0f} trillion"),
        ("I 2075", f"${rows['I']['gdp_2075']/1000:.0f} trillion"),
        ("B cumulative", f"${-rows['B']['cumulative_additional']/1000:.0f} trillion"),
        ("combined start", f"${res['_combined_baseline'][2025]/1000:.1f} trillion"),
        ("H Europe", f"+${rows['H']['additional_2075_europe']/1000:.2f}tn"),
        ("H Russia", f"+${rows['H']['additional_2075_russia']/1000:.2f}tn"),
        ("J Russia", f"+${rows['J']['additional_2075_russia']/1000:.2f}tn"),
    ]
    from models import peace_model
    pm = peace_model.summary()
    out += [
        ("peace vs C", f"${pm['europe_vs_C_2075']/1000:.1f} trillion a year to Europe by 2075, {pm['europe_vs_C_pct']:.1f}% more output"),
        ("peace cum vs C", f"${pm['cum_europe_vs_C']/1000:.0f} trillion cumulatively"),
        ("peace avoided", f"+${pm['avoided_shocks_2075']/1000:.2f} trillion"),
        ("peace energy", f"+${pm['channels_2075']['Cheaper energy']/1000:.2f} trillion"),
        ("peace capital", f"+${pm['channels_2075']['Peace-dividend capital']/1000:.2f} trillion"),
        ("peace market", f"+${pm['channels_2075']['Russian market growth']/1000:.2f} trillion"),
        ("peace trade", f"+${pm['channels_2075']['Trade (ifo)']/1000:.2f} trillion"),
        ("peace vs A", f"+${pm['europe_vs_A_2075']/1000:.1f} trillion (+{pm['europe_vs_A_pct']:.1f}%)"),
        ("peace russia", f"+${pm['russia_gain_2075']/1000:.1f} trillion a year by 2075"),
        ("peace europe 2075", f"**${pm['europe_2075']/1000:.1f}tn**"),
        ("peace russia 2075", f"**${pm['russia_2075']/1000:.1f}tn**"),
        ("peace combined", f"**${pm['combined_2075']/1000:.1f}tn**"),
        ("peace combined vs base", f"${(pm['combined_2075']-pm['combined_base_2075'])/1000:.1f} trillion larger than ordinary growth"),
        ("peace capital stock", f"${pm['capital_stock_2075_usd_bn']/1000:.1f} trillion by 2075 from ${pm['cumulative_reinvestment_usd_bn']/1000:.1f} trillion"),
        ("peace+AI", f"${pm['transformation_europe_2075']/1000:.1f} trillion, {pm['transformation_growth_pct']:.2f}% a year"),
        ("export share", f"{pm['export_share_pct']:.2f}% of EU GDP"),
        ("sens low", f"+${min(pm['sensitivity_vs_A_2075']['energy_low'], pm['sensitivity_vs_A_2075']['capital_low'])/1000:.1f} trillion to +${max(pm['sensitivity_vs_A_2075']['energy_high'], pm['sensitivity_vs_A_2075']['capital_high'])/1000:.1f} trillion"),
    ]
    for k in "ABCDEFIGHJKL":
        r = rows[k]
        cells = " | ".join(t(r[f"gdp_{y}"]) for y in (2025, 2035, 2045, 2055, 2065, 2075))
        out.append((f"table {k}", f"| {cells} | {r['avg_growth_pct']:.2f}% |"))
    for k in "BCDEFIGHJ":
        r = rows[k]
        cells = " | ".join(f"{r[f'additional_{y}']/1000:+.1f}" for y in (2035, 2045, 2055, 2065, 2075))
        out.append((f"additional {k}", f"| {cells} | {r['cumulative_additional']/1000:+.0f} | {r['cumulative_additional_pv3']/1000:+.0f} |"))
    return out


def check(text: str | None = None) -> list[str]:
    raw = text if text is not None else ARTICLE.read_text(encoding="utf-8")
    text = raw
    text = text.replace("\u2212", "-").replace("&#36;", "$")
    failures = [f"{name}: '{s}' not found" for name, s in expected_strings() if s not in text]
    for img in re.findall(r"\]\((/images/post/europes-trillion-dollar-trap/[^)]+)\)", text):
        if not (FIG_DIR / Path(img).name).exists():
            failures.append(f"missing image {img}")
    raw_body = raw.split("+++", 2)[-1]
    if '<div class="mathjax_ignore">' not in raw_body:
        failures.append("article body must be wrapped in <div class=\"mathjax_ignore\"> (site-wide MathJax 3 uses $ delimiters)")
    if "$" in raw_body:
        failures.append("raw $ in article body: MathJax/passthrough would typeset it; write &#36;")
    for bad in [r"\bThe \[\[\d+\]\]", r"^\[\[\d+\]\] show", r"The \[\d+\] "]:
        if re.search(bad, text, re.M):
            failures.append(f"malformed reference prose: {bad}")
    return failures


if __name__ == "__main__":
    f = check()
    print("\n".join(f) if f else f"OK: {len(expected_strings())} model values found in the article")
    sys.exit(1 if f else 0)
