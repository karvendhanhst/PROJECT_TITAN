from titan.domain.account.account_type import AccountType


def test_enum_values():
    assert AccountType.ASSET.value == "asset"
    assert AccountType.LIABILITY.value == "liability"
    assert AccountType.EQUITY.value == "equity"
    assert AccountType.INCOME.value == "income"
    assert AccountType.EXPENSE.value == "expense"


def test_display_name():
    assert AccountType.ASSET.display_name == "Asset"
    assert AccountType.INCOME.display_name == "Income"