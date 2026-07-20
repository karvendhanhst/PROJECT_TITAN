from titan.domain.account.account import Account


def test_enum_values() -> None:
    assert Account.REVENUE.value == "revenue"
    assert Account.NET_INCOME.value == "net_income"
    assert Account.CASH_AND_EQUIVALENTS.value == "cash_and_equivalents"
    assert Account.FREE_CASH_FLOW.value == "free_cash_flow"
    assert Account.UNKNOWN.value == "unknown"


def test_display_name() -> None:
    assert Account.NET_INCOME.display_name == "Net Income"
    assert (
        Account.CASH_AND_EQUIVALENTS.display_name
        == "Cash And Equivalents"
    )
    assert Account.UNKNOWN.display_name == "Unknown"