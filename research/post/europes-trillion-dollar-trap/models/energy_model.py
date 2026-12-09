"""Energy calculations used in the article: AEAP savings as GDP shares, the ECB terms-of-trade decomposition,
the author's industrial energy-premium range and a 1 GW computing facility example."""
from __future__ import annotations

from .common import assumptions


def aeap_share_of_gdp() -> dict:
    a = assumptions()
    gdp = a["ledger"]["eu_gdp_2025_eurostat"]["value_bn_eur"]
    s = a["investment_needs"]["aeap_savings_bn_eur"]["value"]
    return {y: {"bn": v, "pct_2025_gdp": 100 * v / gdp} for y, v in s.items()}


def tot_decomposition() -> dict:
    e = assumptions()["energy_shock"]
    total = e["ecb_tot_loss_pp_gdp"]["value"]
    inc, exp_ = e["ecb_income_component_pp"]["value"], e["ecb_expenditure_component_pp"]["value"]
    return {"total": total, "income": inc, "expenditure": exp_, "residual": round(total - inc - exp_, 10),
            "pn_direct": e["ecb_production_network_direct_pp"]["value"],
            "pn_total": e["ecb_production_network_total_pp"]["value"],
            "svar": e["ecb_svar_gdp_pp"]["value"]}


def industrial_premium_range(elec_twh=400, elec_gap=(40, 55), gas_twh=900, gas_gap=(20, 25)) -> dict:
    """Author's order-of-magnitude premium of EU industry vs US reference prices (EUR bn/yr). Not official."""
    lo = (elec_twh * elec_gap[0] + gas_twh * gas_gap[0]) / 1000
    hi = (elec_twh * elec_gap[1] + gas_twh * gas_gap[1]) / 1000
    gdp = assumptions()["ledger"]["eu_gdp_2025_eurostat"]["value_bn_eur"]
    return {"low_bn": lo, "high_bn": hi, "low_pct": 100 * lo / gdp, "high_pct": 100 * hi / gdp,
            "fifty_year_low_tn": lo * 50 / 1000, "fifty_year_high_tn": hi * 50 / 1000}


def compute_facility(gw=1.0, load=0.9, prices=(50, 110)) -> dict:
    twh = gw * load * 8760 / 1000
    bills = [twh * p for p in prices]  # TWh x EUR/MWh = EUR million
    return {"twh": twh, "bills_m": bills, "difference_m": bills[1] - bills[0], "ten_year_bn": 10 * (bills[1] - bills[0]) / 1000}
