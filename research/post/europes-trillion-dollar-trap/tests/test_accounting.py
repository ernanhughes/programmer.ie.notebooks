import json

import pytest

from models import accounting
from models.common import ROOT, assumptions, eur_usd, gdp_eur_bn, gdp_usd_bn, group


def test_currency_conversion_round_trip():
    usd = gdp_usd_bn(group("eu27"))
    assert gdp_eur_bn(group("eu27")) * eur_usd() == pytest.approx(usd)


def test_imf_and_eurostat_eu_gdp_agree_within_1pct():
    d = accounting.denominators()
    assert d["eu27_eur_bn_imf"] == pytest.approx(d["eu27_eur_bn_eurostat"], rel=0.01)


def test_geography_is_consistent():
    eu, nato, wider = set(group("eu27")), set(group("european_nato")), set(group("wider_europe"))
    assert len(eu) == 27 and len(nato) == 30
    assert not nato & set(assumptions()["geography"]["eu_non_nato"])
    assert eu <= wider and "RUS" not in wider and "TUR" in nato and "TUR" not in wider
    assert set(group("european_nato_ex_turkiye")) == nato - {"TUR"}


def test_daily_conversion():
    assert accounting.per_day(365) == pytest.approx(1.0)
    r = {x["key"]: x for x in accounting.ledger()}
    assert r["china"]["per_day_bn"] == pytest.approx(359.8 / 365)


def test_percentage_of_gdp_uses_matching_denominator():
    for r in accounting.ledger():
        expected = "European NATO GDP" if r["key"].startswith("nato") else "EU27 GDP"
        assert r["denom"] == expected
        assert r["pct_gdp"] == pytest.approx(100 * r["bn"] / r["denom_bn"])


def test_defence_envelope_arithmetic():
    e = accounting.defence_envelope(1000.0)
    assert e["benchmark_bn"] == pytest.approx(23)
    assert e["target_total_bn"] == pytest.approx(50)
    assert e["additional_total_bn"] == pytest.approx(27)
    assert e["additional_core_bn"] + e["wider_category_bn"] == pytest.approx(e["additional_total_bn"])


def test_categories_are_distinct_and_never_summed():
    rows = accounting.ledger()
    assert len({r["category"] for r in rows}) >= 5
    # The ledger has no 'total' row: summing net balances, gross purchases and targets is not allowed.
    assert not any("total of" in r["label"].lower() or r["key"] == "sum" for r in rows)


def test_every_ledger_row_has_a_known_source():
    sources = (ROOT / "sources.md").read_text(encoding="utf-8")
    for r in accounting.ledger() + accounting.context_rows():
        assert f"`{r['source']}`" in sources, r["source"]


def test_assumption_sources_are_registered():
    sources = (ROOT / "sources.md").read_text(encoding="utf-8")
    blob = json.dumps(assumptions())
    import re
    for key in set(re.findall(r'"source": "([A-Z0-9_;]+)"', blob)):
        for k in key.split(";"):
            assert f"`{k}`" in sources, k
