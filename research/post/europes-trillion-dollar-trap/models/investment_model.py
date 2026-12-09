"""Defence envelopes, the conditional peace dividend and fifty years of cumulative allocation.

Cumulative spending is not the value of assets. Where a capital stock is shown it is depreciated:
K_t = K_{t-1} x (1 - delta) + I_t.
"""
from __future__ import annotations

from .accounting import defence_envelope, denominators
from .common import assumptions
from .growth_model import YEARS, baseline_rates

TARGET_YEAR = 2035


def nato_gdp_path() -> dict[int, float]:
    """European NATO GDP (EUR bn, constant 2025) grown at the ordinary wider-Europe baseline rate."""
    g0 = denominators()["european_nato_eur_bn"]
    rates = baseline_rates("wider_europe")
    out = {YEARS[0]: g0}
    for y in YEARS[1:]:
        out[y] = out[y - 1] * (1 + rates[y] / 100)
    return out


def _ramp_share(y: int, start_pct: float, end_pct: float) -> float:
    if y >= TARGET_YEAR:
        return end_pct
    return start_pct + (end_pct - start_pct) * (y - YEARS[0]) / (TARGET_YEAR - YEARS[0])


def allocation_paths() -> dict:
    """Annual EUR bn under three allocations, plus cumulative sums and depreciated stocks."""
    d = assumptions()["defence"]
    b, t, core = d["benchmark_2025_pct"]["value"], d["target_total_pct"]["value"], d["target_core_pct"]["value"]
    gdp = nato_gdp_path()
    paths = {
        "Baseline 2.3% held": {y: gdp[y] * b / 100 for y in YEARS},
        "NATO 5% by 2035": {y: gdp[y] * _ramp_share(y, b, t) / 100 for y in YEARS},
        "Core 3.5% + 1.5% civilian": {y: gdp[y] * _ramp_share(y, b, core) / 100 for y in YEARS},
    }
    civilian = {y: gdp[y] * _ramp_share(y, 0.0, t - core) / 100 for y in YEARS}
    cum = {k: _cumulate(v) for k, v in paths.items()}
    dm, dp = d["depreciation_military_equipment"]["value"], d["depreciation_productive_infrastructure"]["value"]
    # Investment share of defence budgets: ESM reports ~20% of EU defence spending is investment.
    mil_inv_share = 0.20
    stocks = {
        "Military equipment stock (5% path)": _stock({y: paths["NATO 5% by 2035"][y] * mil_inv_share for y in YEARS}, dm),
        "Productive infrastructure stock (1.5% civilian)": _stock(civilian, dp),
    }
    return {"gdp": gdp, "annual": paths, "civilian_annual": civilian, "cumulative": cum, "stocks": stocks,
            "mil_investment_share": mil_inv_share}


def _cumulate(p: dict[int, float]) -> dict[int, float]:
    s, out = 0.0, {}
    for y in YEARS:
        if y > YEARS[0]:
            s += p[y]
        out[y] = s
    return out


def _stock(inv: dict[int, float], delta: float) -> dict[int, float]:
    k, out = 0.0, {}
    for y in YEARS:
        if y > YEARS[0]:
            k = k * (1 - delta) + inv[y]
        out[y] = k
    return out


def peace_dividend() -> dict:
    """Conditional reallocation at 2025 GDP: 5% envelope vs a settlement sensitivity."""
    d = assumptions()["defence"]
    gdp = denominators()["european_nato_eur_bn"]
    env = defence_envelope(gdp)
    settle = d["settlement_sensitivity_total_pct"]["value"]
    settle_bn = gdp * settle / 100
    gross = env["target_total_bn"] - settle_bn
    avail = gross * d["share_of_difference_available_for_civilian_use"]["value"]
    shares = d["civilian_allocation_shares"]["value"]
    return {"gdp_bn": gdp, "envelope_5pct_bn": env["target_total_bn"], "core_bn": env["target_core_bn"],
            "wider_bn": env["wider_category_bn"], "settlement_pct": settle, "settlement_bn": settle_bn,
            "gross_difference_bn": gross, "available_bn": avail,
            "allocation_bn": {k: avail * v for k, v in shares.items()}}
