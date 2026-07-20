from titan.domain.account.account import Account
from titan.domain.account.alias import Alias


def test_alias_creation() -> None:
    alias = Alias(
        name="Revenue From Operations",
        account=Account.REVENUE,
    )

    assert alias.name == "Revenue From Operations"
    assert alias.account == Account.REVENUE
    assert alias.confidence == 1.0
    assert alias.source == "manual"


def test_normalized_name() -> None:
    alias = Alias(
        name="   Revenue    From   Operations   ",
        account=Account.REVENUE,
    )

    assert alias.normalized_name == "revenue from operations"