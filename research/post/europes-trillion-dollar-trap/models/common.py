"""Shared loaders. All model inputs come from assumptions.json, scenarios.json and data/raw."""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
OUTPUTS = ROOT / "outputs"


@lru_cache(maxsize=None)
def assumptions() -> dict:
    return json.loads((ROOT / "assumptions.json").read_text(encoding="utf-8"))


@lru_cache(maxsize=None)
def scenarios() -> dict:
    return json.loads((ROOT / "models" / "scenarios.json").read_text(encoding="utf-8"))["scenarios"]


@lru_cache(maxsize=None)
def imf(indicator: str) -> dict:
    """IMF World Economic Outlook DataMapper series: {country: {year: value}}."""
    data = json.loads((RAW / f"imf_{indicator}.json").read_text(encoding="utf-8"))
    return data["values"][indicator]


def eur_usd() -> float:
    return assumptions()["meta"]["eur_usd_2025"]["value"]


def group(name: str) -> list[str]:
    g = assumptions()["geography"]
    if name == "eu27":
        return list(g["eu27"])
    if name == "wider_europe":
        return g["eu27"] + g["uk"] + g["efta"]
    if name == "european_nato":
        return [c for c in g["eu27"] if c not in g["eu_non_nato"]] + g["european_nato_non_eu"]
    if name == "european_nato_ex_turkiye":
        return [c for c in group("european_nato") if c != "TUR"]
    if name in ("russia", "usa", "china"):
        return list(g[name])
    raise KeyError(name)


def gdp_usd_bn(countries: list[str], year: int = 2025) -> float:
    s = imf("NGDPD")
    return float(sum(s[c][str(year)] for c in countries))


def gdp_eur_bn(countries: list[str], year: int = 2025) -> float:
    return gdp_usd_bn(countries, year) / eur_usd()


def population_m(countries: list[str], year: int = 2025) -> float:
    s = imf("LP")
    return float(sum(s[c][str(year)] for c in countries))


def weighted_growth(countries: list[str], year: int) -> float:
    """GDP-weighted real growth (%) using 2025 USD GDP weights."""
    g = imf("NGDP_RPCH")
    w = {c: imf("NGDPD")[c]["2025"] for c in countries}
    tot = sum(w.values())
    return float(sum(w[c] * g[c][str(year)] for c in countries) / tot)


def imf_region_growth(code: str, years: range) -> dict[int, float]:
    g = imf("NGDP_RPCH")[code]
    return {y: float(g[str(y)]) for y in years if str(y) in g}
