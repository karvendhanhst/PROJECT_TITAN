import pytest

from titan.valuation.wacc.formulas import (
    calculate_after_tax_cost_of_debt,
    calculate_cost_of_equity,
    calculate_debt_weight,
    calculate_equity_weight,
    calculate_wacc,
)


def test_calculate_cost_of_equity():
    assert calculate_cost_of_equity(0.07, 1.2, 0.06) == pytest.approx(0.142)


def test_after_tax_cost_of_debt():
    assert calculate_after_tax_cost_of_debt(0.10, 0.25) == pytest.approx(0.075)


def test_equity_weight():
    assert calculate_equity_weight(800, 200) == 0.8


def test_debt_weight():
    assert calculate_debt_weight(800, 200) == 0.2


def test_wacc():
    result = calculate_wacc(
        cost_of_equity=0.142,
        after_tax_cost_of_debt=0.075,
        equity_weight=0.8,
        debt_weight=0.2,
    )

    assert round(result, 4) == 0.1286