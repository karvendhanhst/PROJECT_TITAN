from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.taxonomy.alias_index import AliasIndex


def make_definition() -> AccountDefinition:
    return AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=(
            "Sales",
            "Turnover",
            "Revenue From Operations",
        ),
    )


def test_lookup_display_name() -> None:
    index = AliasIndex([make_definition()])

    assert index.lookup("Revenue") == Account.REVENUE


def test_lookup_alias() -> None:
    index = AliasIndex([make_definition()])

    assert index.lookup("Sales") == Account.REVENUE


def test_lookup_whitespace() -> None:
    index = AliasIndex([make_definition()])

    assert (
        index.lookup("  Revenue    From   Operations ")
        == Account.REVENUE
    )


def test_unknown_alias() -> None:
    index = AliasIndex([make_definition()])

    assert index.lookup("Random Label") is None