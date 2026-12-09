"""Europe's economic ledger: annual amounts, daily equivalents and shares of the right GDP denominator.

Net balances, gross purchases and public commitments are kept in separate categories and are never summed.
"""
from __future__ import annotations

from .common import assumptions, gdp_eur_bn, group


def denominators() -> dict:
    a = assumptions()
    return {
        "eu27_eur_bn_eurostat": a["ledger"]["eu_gdp_2025_eurostat"]["value_bn_eur"],
        "eu27_eur_bn_imf": gdp_eur_bn(group("eu27")),
        "wider_europe_eur_bn": gdp_eur_bn(group("wider_europe")),
        "european_nato_eur_bn": gdp_eur_bn(group("european_nato")),
        "european_nato_ex_tur_eur_bn": gdp_eur_bn(group("european_nato_ex_turkiye")),
    }


def per_day(bn: float) -> float:
    return bn / assumptions()["meta"]["days_per_year"]


def defence_envelope(gdp_bn: float) -> dict:
    d = assumptions()["defence"]
    b, t, core, wide = (d["benchmark_2025_pct"]["value"], d["target_total_pct"]["value"],
                        d["target_core_pct"]["value"], d["target_wider_pct"]["value"])
    out = {
        "gdp_bn": gdp_bn,
        "benchmark_bn": gdp_bn * b / 100,
        "target_total_bn": gdp_bn * t / 100,
        "target_core_bn": gdp_bn * core / 100,
        "wider_category_bn": gdp_bn * wide / 100,
        "additional_total_bn": gdp_bn * (t - b) / 100,
        "additional_core_bn": gdp_bn * (core - b) / 100,
    }
    out["additional_total_per_day_bn"] = per_day(out["additional_total_bn"])
    out["target_total_per_day_bn"] = per_day(out["target_total_bn"])
    out["additional_core_per_day_bn"] = per_day(out["additional_core_bn"])
    return out


def ledger() -> list[dict]:
    """Rows for the commitments table and figures 01-02."""
    a = assumptions()
    L, inv = a["ledger"], a["investment_needs"]
    den = denominators()
    eu = den["eu27_eur_bn_eurostat"]
    nato = defence_envelope(den["european_nato_eur_bn"])
    rows = [
        {"key": "china", "label": "Goods trade deficit with China", "bn": L["china_goods_deficit_2025"]["value_bn_eur"],
         "denom": "EU27 GDP", "denom_bn": eu, "scope": "EU27, 2025", "category": "Net bilateral goods balance", "status": "Observed", "source": "EUROSTAT_CHINA"},
        {"key": "energy", "label": "Energy imports (oil, gas, coal)", "bn": L["energy_imports_2025"]["value_bn_eur"],
         "denom": "EU27 GDP", "denom_bn": eu, "scope": "EU27, 2025", "category": "Gross import expenditure", "status": "Observed", "source": "EUROSTAT_ENERGY"},
        {"key": "software", "label": "US software and cloud purchases", "bn": L["us_software_cloud"]["value_bn_eur"],
         "denom": "EU27 GDP", "denom_bn": eu, "scope": "EU27 firms, c.2024", "category": "Gross commercial purchases", "status": "Estimate (consultancy)", "source": "ASTERES"},
        {"key": "nato_now", "label": "European NATO defence at 2.3%", "bn": nato["benchmark_bn"],
         "denom": "European NATO GDP", "denom_bn": nato["gdp_bn"], "scope": "30 European Allies, 2025", "category": "Public expenditure (NATO definition)", "status": "Estimate", "source": "NATO_5PCT"},
        {"key": "nato_add", "label": "Additional NATO-counted envelope, 2.3% to 5%", "bn": nato["additional_total_bn"],
         "denom": "European NATO GDP", "denom_bn": nato["gdp_bn"], "scope": "30 European Allies, at 2025 GDP", "category": "Public commitment (incl. up to 1.5% wider security)", "status": "Target (2035)", "source": "NATO_HAGUE"},
        {"key": "nato_core_add", "label": "of which core defence, 2.3% to 3.5%", "bn": nato["additional_core_bn"],
         "denom": "European NATO GDP", "denom_bn": nato["gdp_bn"], "scope": "30 European Allies, at 2025 GDP", "category": "Public commitment (core)", "status": "Target (2035)", "source": "NATO_HAGUE"},
        {"key": "nato_total", "label": "Total NATO-counted envelope at 5%", "bn": nato["target_total_bn"],
         "denom": "European NATO GDP", "denom_bn": nato["gdp_bn"], "scope": "30 European Allies, at 2025 GDP", "category": "Public commitment", "status": "Target (2035)", "source": "NATO_HAGUE"},
        {"key": "draghi", "label": "Draghi additional investment need (midpoint)", "bn": sum(inv["draghi_additional_bn_eur"]["value"]) / 2,
         "denom": "EU27 GDP", "denom_bn": eu, "scope": "EU27, annual", "category": "Investment requirement (public + private)", "status": "Estimate", "source": "DRAGHI"},
        {"key": "ecb", "label": "ECB additional strategic spending need", "bn": inv["ecb_strategic_additional_bn_eur"]["value"],
         "denom": "EU27 GDP", "denom_bn": eu, "scope": "EU27, average 2025-31", "category": "Spending requirement (green, digital, defence)", "status": "Estimate", "source": "ECB_BLOG_2025"},
    ]
    for r in rows:
        r["per_day_bn"] = per_day(r["bn"])
        r["pct_gdp"] = 100 * r["bn"] / r["denom_bn"]
    return rows


def context_rows() -> list[dict]:
    L = assumptions()["ledger"]
    return [
        {"label": "EU goods trade surplus with the world", "bn": L["eu_goods_trade_surplus_2025"]["value_bn_eur"], "scope": "EU27, 2025", "source": "EUROSTAT_TRADE_TOTAL"},
        {"label": "Euro-area current-account surplus", "bn": L["euro_area_current_account_2025"]["value_bn_eur"], "scope": "Euro area, 2025", "source": "ECB_BOP"},
    ]
