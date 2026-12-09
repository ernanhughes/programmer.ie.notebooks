import pytest

from models.growth_model import (END, START, YEARS, _ramp, baseline_rates, cagr, doubling_rates, project, run_all,
                                 start_gdp, summary)


@pytest.fixture(scope="module")
def res():
    return run_all()


def test_compounding():
    p = project("wider_europe", [], base={y: 1.0 for y in YEARS[1:]})
    assert p[END] / p[START] == pytest.approx(1.01 ** 50)


def test_doubling_rates():
    d = doubling_rates(0.0114)
    assert 100 * d["double_today"] == pytest.approx(1.396, abs=0.001)
    assert 100 * d["double_trajectory"] == pytest.approx(2.55, abs=0.005)


def test_baseline_is_positive_and_not_zero_growth(res):
    a = res["A"]["gdp"]
    assert 1.0 < 100 * cagr(a) < 1.5
    assert all(r > 0 for r in baseline_rates("wider_europe").values())


def test_all_scenarios_share_start_point(res):
    for k in "ABCDEFI":
        assert res[k]["gdp"][START] == pytest.approx(res["A"]["gdp"][START])
    for k in "GHJ":
        assert res[k]["gdp"][START] == pytest.approx(res["_combined_baseline"][START])


def test_russia_baseline_not_counted_as_dividend(res):
    for k in "GHJ":
        add_2025 = res[k]["gdp"][START] - res[k]["baseline"][START]
        assert add_2025 == pytest.approx(0)
        assert res[k]["baseline"][END] == pytest.approx(res["A"]["gdp"][END] + res["_russia_baseline"][END])
        # Before the conditional start year nothing changes on the Russian side
        assert res[k]["russia"][2029] == pytest.approx(res[k]["russia_baseline"][2029])
    for k in "GH":
        assert res[k]["gdp"][2029] == pytest.approx(res[k]["baseline"][2029])


def test_additional_output_is_scenario_minus_baseline(res):
    rows = {r["key"]: r for r in summary(res)}
    for k in "BCDEFI":
        assert rows[k]["additional_2075"] == pytest.approx(res[k]["gdp"][END] - res["A"]["gdp"][END])
    assert rows["A"]["additional_2075"] == 0


def test_adverse_scenarios_below_baseline(res):
    for k in "BC":
        assert all(res[k]["gdp"][y] <= res["A"]["gdp"][y] + 1e-9 for y in YEARS)


def test_level_effect_is_one_time():
    p = project("wider_europe", [{"type": "level", "start": 2026, "end": 2040, "pct": 1.0}])
    b = project("wider_europe", [])
    assert p[2040] / b[2040] == pytest.approx(1.01)
    assert p[2075] / b[2075] == pytest.approx(1.01)


def test_ramp():
    assert _ramp(2025, 2026, 2035) == 0 and _ramp(2035, 2026, 2035) == 1 and 0 < _ramp(2030, 2026, 2035) < 1


def test_cumulative_is_not_annual(res):
    rows = {r["key"]: r for r in summary(res)}
    assert abs(rows["I"]["cumulative_additional"]) > abs(rows["I"]["additional_2075"]) * 10


def test_start_gdp_from_imf():
    assert 26_000 < start_gdp("wider_europe") < 28_000
