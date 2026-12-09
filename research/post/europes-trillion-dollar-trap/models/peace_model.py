"""Integrated peace-and-partnership scenario (P) and its comparators.

Channels for Europe (wider Europe geography), each additive in output terms and reported separately:
  1. trade      - ifo deep FTA real-income level effect, phased in after the settlement
  2. energy     - reversal of the 2022 energy-shock GDP loss (ECB), phased in
  3. capital    - the conditional peace dividend invested in civilian capital:
                  K_t = (1 - delta) K_{t-1} + I_{t-lag};  dY_t = MPK x efficiency x K_t
  4. market     - Europe's net value added from exports to a faster-growing Russia
  5. avoided shocks - measured by comparing P with the confrontation path (scenario C), not added to P
Russia: converges at Poland's 2004-24 average growth for 30 years. Russia's existing GDP is never a dividend:
every comparison uses the same combined starting GDP.
"""
from __future__ import annotations

from .accounting import denominators
from .common import assumptions, eur_usd
from .growth_model import END, START, YEARS, _components, _ramp, baseline_rates, project, start_gdp


def _p():
    return assumptions()["peace_partnership"]


def russia_path(convergence: bool = True, tech_pp: float = 0.0) -> dict[int, float]:
    p = _p()
    base = baseline_rates("russia")
    if convergence:
        c = p["russia_convergence_growth_pct"]
        a, b = c["window"]
        for y in YEARS[1:]:
            if a <= y <= b:
                base[y] = c["value"]
            elif y > b:
                base[y] = c["after"]
    comps = [{"type": "growth_delta", "start": p["settlement_year"]["value"] + 1, "end": END, "pp": tech_pp}] if tech_pp else []
    return project("russia", comps, base=base)


def capital_channel(gdp_path_usd: dict[int, float], mpk: float | None = None, eff: float | None = None,
                    delta: float | None = None, lag: int | None = None) -> dict:
    p = _p()
    mpk = p["gross_marginal_product_of_capital"]["value"] if mpk is None else mpk
    eff = p["investment_efficiency"]["value"] if eff is None else eff
    delta = p["depreciation"]["value"] if delta is None else delta
    lag = p["construction_lag_years"]["value"] if lag is None else lag
    s0 = p["settlement_year"]["value"]
    share = p["reinvestment_share_of_gdp_pct"]["value"] / 100
    # investment base: European NATO ex-Turkiye GDP, grown with wider-Europe ordinary GDP
    base0 = denominators()["european_nato_ex_tur_eur_bn"] * eur_usd()
    ratio = base0 / gdp_path_usd[START]
    inv = {y: (share * ratio * gdp_path_usd[y] * _ramp(y, s0, s0 + 5) if y >= s0 else 0.0) for y in YEARS}
    K, k, cum = {}, 0.0, {}
    c = 0.0
    for y in YEARS:
        arriving = inv.get(y - lag, 0.0)
        k = k * (1 - delta) + arriving
        K[y] = k
        c += inv[y]
        cum[y] = c
    dY = {y: mpk * eff * K[y] for y in YEARS}
    return {"investment": inv, "capital": K, "cumulative_investment": cum, "output": dY}


def run(energy_pct: float | None = None, mpk: float | None = None, eff: float | None = None,
        convergence: bool = True, transformation: bool = False) -> dict:
    p = _p()
    s0, n = p["settlement_year"]["value"], p["phase_in_years"]["value"]
    energy_pct = p["energy_level_europe_pct"]["value"] if energy_pct is None else energy_pct
    eu_comps = _components("I") if transformation else []
    eu_core = project("wider_europe", eu_comps)          # trend path (A, or I if transformation)
    ru_base = project("russia", [])
    ru = russia_path(convergence, p["russia_tech_uplift_pp"]["value"] if transformation else 0.0)
    trade = {y: eu_core[y] * p["trade_level_europe_pct"]["value"] / 100 * _ramp(y, s0, s0 + n) for y in YEARS}
    energy = {y: eu_core[y] * energy_pct / 100 * _ramp(y, s0, s0 + n) for y in YEARS}
    cap = capital_channel(eu_core, mpk, eff)
    ex = p["eu_exports_to_russia_2021_bn_eur"]
    s_x = (ex["goods"] + ex["services"]) / p["eu_gdp_2021_bn_eur"]["value"]
    va, pt = p["export_value_added_share"]["value"], p["export_net_passthrough"]["value"]
    market = {y: (s_x * va * pt * (ru[y] / ru_base[y] - 1) * eu_core[y] if y >= s0 else 0.0) for y in YEARS}
    eu = {y: eu_core[y] + trade[y] + energy[y] + cap["output"][y] + market[y] for y in YEARS}
    A = project("wider_europe", [])
    C = project("wider_europe", _components("C"))
    return {"europe": eu, "russia": ru, "europe_A": A, "europe_C": C, "europe_core": eu_core, "russia_base": ru_base,
            "channels": {"Trade (ifo)": trade, "Cheaper energy": energy, "Peace-dividend capital": cap["output"],
                         "Russian market growth": market},
            "capital": cap, "export_share": s_x,
            "combined": {y: eu[y] + ru[y] for y in YEARS}, "combined_base": {y: A[y] + ru_base[y] for y in YEARS}}


def summary() -> dict:
    r = run()
    t = run(transformation=True)
    A, C = r["europe_A"], r["europe_C"]
    ch = {k: v[END] for k, v in r["channels"].items()}
    avoided = A[END] - C[END]
    sens = {
        "energy_low": run(energy_pct=_p()["energy_level_europe_pct"]["low"])["europe"][END] - A[END],
        "energy_high": run(energy_pct=_p()["energy_level_europe_pct"]["high"])["europe"][END] - A[END],
        "capital_low": run(mpk=_p()["gross_marginal_product_of_capital"]["low"], eff=_p()["investment_efficiency"]["low"])["europe"][END] - A[END],
        "capital_high": run(mpk=_p()["gross_marginal_product_of_capital"]["high"], eff=_p()["investment_efficiency"]["high"])["europe"][END] - A[END],
        "no_convergence": run(convergence=False)["europe"][END] - A[END],
    }
    cum = lambda a, b: sum(a[y] - b[y] for y in YEARS[1:])  # noqa: E731
    g = lambda path: 100 * ((path[END] / path[START]) ** (1 / (END - START)) - 1)  # noqa: E731
    return {
        "europe_2075": r["europe"][END], "europe_A_2075": A[END], "europe_C_2075": C[END],
        "europe_vs_A_2075": r["europe"][END] - A[END], "europe_vs_C_2075": r["europe"][END] - C[END],
        "channels_2075": ch, "avoided_shocks_2075": avoided,
        "europe_vs_A_pct": 100 * (r["europe"][END] / A[END] - 1), "europe_vs_C_pct": 100 * (r["europe"][END] / C[END] - 1),
        "russia_2075": r["russia"][END], "russia_base_2075": r["russia_base"][END],
        "russia_gain_2075": r["russia"][END] - r["russia_base"][END],
        "combined_2075": r["combined"][END], "combined_base_2075": r["combined_base"][END],
        "combined_start": r["combined"][START], "combined_base_start": r["combined_base"][START],
        "cum_europe_vs_A": cum(r["europe"], A), "cum_europe_vs_C": cum(r["europe"], C),
        "cum_russia": cum(r["russia"], r["russia_base"]),
        "capital_stock_2075_usd_bn": r["capital"]["capital"][END],
        "cumulative_reinvestment_usd_bn": r["capital"]["cumulative_investment"][END],
        "export_share_pct": 100 * r["export_share"],
        "europe_growth_pct": g(r["europe"]), "russia_growth_pct": g(r["russia"]),
        "transformation_europe_2075": t["europe"][END], "transformation_vs_A_2075": t["europe"][END] - A[END],
        "transformation_growth_pct": g(t["europe"]), "transformation_russia_2075": t["russia"][END],
        "transformation_vs_C_2075": t["europe"][END] - C[END],
        "doubling_target_2075": 2 * A[END],
        "sensitivity_vs_A_2075": sens,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(summary(), indent=1, default=float))
