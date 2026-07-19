from titan.valuation.enterprise_value.formulas import (
    calculate_enterprise_value,
)


def test_enterprise_value():

    ev = calculate_enterprise_value(
        discounted_fcffs=(
            100,
            120,
            140,
        ),
        discounted_terminal_value=1500,
    )

    assert ev == 1860