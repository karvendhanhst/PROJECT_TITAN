from titan.domain.account.account_nature import AccountNature


def test_enum_values() -> None:
    assert AccountNature.CURRENT.value == "current"
    assert AccountNature.NON_CURRENT.value == "non_current"
    assert AccountNature.OPERATING.value == "operating"
    assert AccountNature.NON_OPERATING.value == "non_operating"
    assert AccountNature.INVESTING.value == "investing"
    assert AccountNature.FINANCING.value == "financing"
    assert AccountNature.TAX.value == "tax"
    assert AccountNature.DISCLOSURE.value == "disclosure"
    assert AccountNature.UNKNOWN.value == "unknown"


def test_display_name() -> None:
    assert AccountNature.NON_CURRENT.display_name == "Non Current"
    assert AccountNature.NON_OPERATING.display_name == "Non Operating"
    assert AccountNature.INVESTING.display_name == "Investing"
    assert AccountNature.UNKNOWN.display_name == "Unknown"