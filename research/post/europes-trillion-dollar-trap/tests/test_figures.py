import xml.etree.ElementTree as ET

import validate_figures
from check_article import ARTICLE, check

from models import investment_model


def test_all_required_figures_valid():
    assert validate_figures.validate() == []


def test_figures_referenced_in_article():
    text = ARTICLE.read_text(encoding="utf-8")
    for name in validate_figures.REQUIRED:
        assert name in text, name


def test_article_values_match_model():
    fails = [f for f in check() if not f.startswith("missing image") or "hero" not in f]
    assert fails == []


def test_svg_parse():
    for name in validate_figures.REQUIRED:
        ET.parse(validate_figures.FIG_DIR / name)


def test_capital_stock_depreciates_below_cumulative_spend():
    ap = investment_model.allocation_paths()
    k = "Productive infrastructure stock (1.5% civilian)"
    civ_cum = sum(ap["civilian_annual"][y] for y in ap["civilian_annual"] if y > 2025)
    assert ap["stocks"][k][2075] < civ_cum


def test_peace_dividend_conditional_fraction():
    p = investment_model.peace_dividend()
    assert p["available_bn"] < p["gross_difference_bn"]
    assert abs(sum(p["allocation_bn"].values()) - p["available_bn"]) < 1e-6
