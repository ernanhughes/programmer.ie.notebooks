import pytest

from models import peace_model
from models.growth_model import END, START, YEARS


@pytest.fixture(scope="module")
def run():
    return peace_model.run()


def test_same_starting_point(run):
    assert run["combined"][START] == pytest.approx(run["combined_base"][START])
    assert run["europe"][START] == pytest.approx(run["europe_A"][START])


def test_nothing_before_settlement(run):
    s0 = peace_model._p()["settlement_year"]["value"]
    for y in range(START, s0):
        assert run["europe"][y] == pytest.approx(run["europe_A"][y])


def test_channels_sum_to_europe_gain(run):
    gain = run["europe"][END] - run["europe_A"][END]
    assert sum(v[END] for v in run["channels"].values()) == pytest.approx(gain)


def test_capital_accumulation_and_depreciation():
    flat = {y: 1000.0 for y in YEARS}
    c = peace_model.capital_channel(flat, mpk=0.1, eff=1.0, delta=0.05, lag=0)
    k = c["capital"]
    assert k[END] < c["cumulative_investment"][END]          # depreciation bites
    assert c["output"][END] == pytest.approx(0.1 * k[END])    # output from capital, not from spending


def test_construction_lag_delays_output():
    flat = {y: 1000.0 for y in YEARS}
    s0 = peace_model._p()["settlement_year"]["value"]
    c = peace_model.capital_channel(flat, lag=3)
    assert c["output"][s0 + 2] == 0 and c["output"][s0 + 4] > 0


def test_russia_existing_gdp_not_a_dividend(run):
    assert run["russia"][START] == pytest.approx(run["russia_base"][START])


def test_avoided_shocks_equal_A_minus_C():
    sm = peace_model.summary()
    assert sm["europe_vs_C_2075"] == pytest.approx(sm["europe_vs_A_2075"] + sm["avoided_shocks_2075"])


def test_sensitivities_bracket_central():
    sm = peace_model.summary()
    c = sm["europe_vs_A_2075"]
    s = sm["sensitivity_vs_A_2075"]
    assert s["energy_low"] < c < s["energy_high"] and s["capital_low"] < c < s["capital_high"]
    assert s["no_convergence"] < c


def test_transformation_below_doubling_threshold():
    sm = peace_model.summary()
    assert sm["transformation_europe_2075"] < sm["doubling_target_2075"]
