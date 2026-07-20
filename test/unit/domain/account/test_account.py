from titan.domain.account.account import Account


def test_revenue_enum():
    assert Account.REVENUE.value == "REVENUE"


def test_eps_enum():
    assert (
        Account.EARNINGS_PER_SHARE_BASIC.value
        == "EARNINGS_PER_SHARE_BASIC"
    )

    from titan.domain.account.account import Account


def test_total_assets():
    assert (
        Account.TOTAL_ASSETS.value
        == "TOTAL_ASSETS"
    )


def test_trade_receivables():
    assert (
        Account.TRADE_RECEIVABLES.value
        == "TRADE_RECEIVABLES"
    )


def test_property_plant_and_equipment():
    assert (
        Account.PROPERTY_PLANT_AND_EQUIPMENT.value
        == "PROPERTY_PLANT_AND_EQUIPMENT"
    )