def test_gordon_growth():
    tv = gordon_growth(
        final_year_fcff=100,
        discount_rate=0.10,
        terminal_growth_rate=0.03,
    )

    assert round(tv, 2) == 1471.43


def test_exit_multiple():
    tv = exit_multiple(
        final_year_ebitda=200,
        exit_multiple=15,
    )

    assert tv == 3000