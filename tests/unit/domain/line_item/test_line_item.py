from decimal import Decimal

from titan.domain.account.account import Account
from titan.domain.line_item.line_item import LineItem


def test_line_item_creation() -> None:
    item = LineItem(
        account=Account.REVENUE,
        original_label="Revenue From Operations",
        value=Decimal("1250.50"),
    )

    assert item.account == Account.REVENUE
    assert item.original_label == "Revenue From Operations"
    assert item.value == Decimal("1250.50")