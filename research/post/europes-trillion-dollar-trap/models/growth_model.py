"""Fifty-year conditional GDP scenarios, constant 2025 US dollars.

GDP_t = Trend_t x Level_t x Shock_t
  Trend_t = Trend_{t-1} x (1 + g_t), with g_t = baseline growth + scenario deltas (or an override)
  Level_t = product of (1 + effect x ramp_t) for permanent level effects ramped in linearly
  Shock_t = product of (1 + loss) for one-off permanent losses in years <= t

Ordinary growth (scenario A) is always the comparator. "Additional output" is GDP_scenario - GDP_baseline,
computed on the same geography. Russia's existing GDP is never counted as a dividend: Europe-Russia
scenarios are compared with a combined Europe + Russia baseline that starts from the same GDP.
"""
from __future__ import annotations

import math

from .common import assumptions, gdp_usd_bn, group, population_m, scenarios, weighted_growth

START, END = 2025, 2075
YEARS = list(range(START, END + 1))
MILESTONES = [2025, 2035, 2045, 2055, 2065, 2075]
REGION_GROUPS = {"wider_europe": "wider_europe", "russia": "russia", "usa": "usa", "china": "china"}


def start_gdp(region: str) -> float:
    return gdp_usd_bn(group(REGION_GROUPS[region]))


def baseline_rates(region: str, after_override: list | None = None) -> dict[int, float]:
    spec = assumptions()["growth"]["baseline_paths"][region]
    y0, y1 = spec["imf_years"]
    rates = {y: weighted_growth(group(REGION_GROUPS[region]), y) for y in range(y0, y1 + 1)}
    for a, b, r in (after_override or spec["after"]):
        for y in range(a, b + 1):
            rates[y] = float(r)
    missing = [y for y in YEARS[1:] if y not in rates]
    assert not missing, f"baseline gap for {region}: {missing}"
    return rates


def _ramp(year: int, start: int, end: int) -> float:
    if year < start:
        return 0.0
    if year >= end:
        return 1.0
    return (year - start + 1) / (end - start + 1)


def project(region: str, components: list[dict], base: dict[int, float] | None = None, extra_pp: float = 0.0,
            extra_window: tuple[int, int] | None = None) -> dict[int, float]:
    base = dict(base or baseline_rates(region))
    rates = {}
    for y in YEARS[1:]:
        r = base[y]
        if extra_window and extra_window[0] <= y <= extra_window[1]:
            r += extra_pp
        for c in components:
            if c["type"] == "growth_delta" and c["start"] <= y <= c["end"]:
                r += c["pp"]
        for c in components:
            if c["type"] == "override" and c["start"] <= y <= c["end"]:
                r = c["rate"]
        rates[y] = r
    trend = {START: start_gdp(region)}
    for y in YEARS[1:]:
        trend[y] = trend[y - 1] * (1 + rates[y] / 100)
    out = {}
    for y in YEARS:
        level = 1.0
        shock = 1.0
        for c in components:
            if c["type"] == "level":
                level *= 1 + c["pct"] / 100 * _ramp(y, c["start"], c["end"])
            elif c["type"] == "shock" and y >= c["year"]:
                shock *= 1 + c["pct"] / 100
        out[y] = trend[y] * level * shock
    return out


def _components(key: str, side: str | None = None) -> list[dict]:
    s = scenarios()[key]
    if side is None:
        return list(s.get("components", []))
    if key == "J":
        if side == "europe":
            return _components("I") + scenarios()["H"]["components_europe"]
        return scenarios()["H"]["components_russia"] + s["russia_tech"]
    return list(s[f"components_{side}"])


def run_all() -> dict:
    """Return every scenario's annual GDP path plus its comparator."""
    sc = scenarios()
    res: dict = {}
    eu_base = project("wider_europe", [])
    ru_base = project("russia", [])
    us_base = project("usa", [])
    cn_base = project("china", [])
    combined_base = {y: eu_base[y] + ru_base[y] for y in YEARS}
    for k in ["A", "B", "C", "D", "E", "F", "I"]:
        res[k] = {"region": "wider_europe", "gdp": project("wider_europe", _components(k)), "baseline": eu_base}
    for k in ["G", "H", "J"]:
        e = project("wider_europe", _components(k, "europe"))
        r = project("russia", _components(k, "russia"))
        res[k] = {"region": "europe_russia", "gdp": {y: e[y] + r[y] for y in YEARS}, "europe": e, "russia": r,
                  "baseline": combined_base, "europe_baseline": eu_base, "russia_baseline": ru_base}
    res["K"] = {"region": "usa", "gdp": us_base, "baseline": us_base}
    res["L"] = {"region": "china", "gdp": cn_base, "baseline": cn_base}
    m = sc["M"]
    w = tuple(m["window"])
    res["M"] = {"region": "multi",
                "europe": project("wider_europe", [], extra_pp=m["uplift_pp"], extra_window=w),
                "usa": project("usa", [], extra_pp=m["uplift_pp"], extra_window=w),
                "china": project("china", [], extra_pp=m["uplift_pp"], extra_window=w),
                "europe_I": project("wider_europe", _components("I"), extra_pp=m["uplift_pp"], extra_window=w)}
    n = sc["N"]
    res["N"] = {"region": "multi",
                "usa": project("usa", [], base=baseline_rates("usa", [[2031, 2075, n["usa_after_2030"]]])),
                "china": project("china", [], base=baseline_rates("china", n["china_after_2030"]))}
    res["_combined_baseline"] = combined_base
    res["_russia_baseline"] = ru_base
    return res


def cagr(path: dict[int, float], a: int = START, b: int = END) -> float:
    return (path[b] / path[a]) ** (1 / (b - a)) - 1


def summary(res: dict | None = None, discount: float = 0.03) -> list[dict]:
    res = res or run_all()
    sc = scenarios()
    pop25 = {"wider_europe": population_m(group("wider_europe")),
             "europe_russia": population_m(group("wider_europe")) + population_m(group("russia")),
             "usa": population_m(group("usa")), "china": population_m(group("china"))}
    rows = []
    for k in list("ABCDEFGHIJKL"):
        r = res[k]
        g, b = r["gdp"], r["baseline"]
        add = {y: g[y] - b[y] for y in YEARS}
        cum = sum(add[y] for y in YEARS[1:])
        cum_d = sum(add[y] / (1 + discount) ** (y - START) for y in YEARS[1:])
        row = {"key": k, "name": sc[k]["name"], "region": r["region"],
               **{f"gdp_{y}": g[y] for y in MILESTONES},
               "avg_growth_pct": 100 * cagr(g),
               "gdp_per_capita_2025_usd": 1000 * g[START] / pop25[r["region"]],
               **{f"additional_{y}": add[y] for y in MILESTONES},
               "cumulative_additional": cum, "cumulative_additional_pv3": cum_d,
               "investment": sc[k].get("investment", ""), "basis": sc[k].get("basis", ""),
               "confidence": sc[k].get("confidence", "")}
        if r["region"] == "europe_russia":
            row["additional_2075_europe"] = r["europe"][END] - r["europe_baseline"][END]
            row["additional_2075_russia"] = r["russia"][END] - r["russia_baseline"][END]
        rows.append(row)
    return rows


def doubling_rates(baseline_growth: float, years: int = 50) -> dict:
    """Growth needed to double today's economy, and to double the ordinary trajectory's end-point."""
    double_today = 2 ** (1 / years) - 1
    double_trajectory = 2 ** (1 / years) * (1 + baseline_growth) - 1
    return {"years": years, "baseline": baseline_growth, "double_today": double_today,
            "double_trajectory": double_trajectory,
            "baseline_multiple": (1 + baseline_growth) ** years}


def uplift_sensitivity(pps=(0.25, 0.5, 1.0, 1.5)) -> list[dict]:
    """Extra annual 2075 output from a sustained growth uplift over the whole period (wider Europe)."""
    base = project("wider_europe", [])
    out = []
    for pp in pps:
        p = project("wider_europe", [], extra_pp=pp, extra_window=(2026, 2075))
        out.append({"uplift_pp": pp, "gdp_2075": p[END], "additional_2075": p[END] - base[END],
                    "ratio_to_baseline_2075": p[END] / base[END]})
    return out


def historical_eu_growth() -> dict[int, float]:
    from .common import imf_region_growth
    return imf_region_growth("EU", range(2000, 2026))


if __name__ == "__main__":
    for r in summary():
        print(f"{r['key']} {r['name'][:45]:45s} 2075 {r['gdp_2075']/1000:6.1f}tn  avg {r['avg_growth_pct']:.2f}%  add2075 {r['additional_2075']/1000:6.1f}tn")
    a = run_all()["A"]["gdp"]
    print("A cagr", 100 * cagr(a), doubling_rates(cagr(a)))
    print(uplift_sensitivity())
    _ = math
