from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType


def test_account_definition_creation() -> None:
    definition = AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=("Sales", "Revenue From Operations"),
        required=True,
        description="Top line revenue.",
    )

    assert definition.account == Account.REVENUE
    assert definition.display_name == "Revenue"
    assert definition.statement == StatementType.INCOME
    assert definition.account_type == AccountType.INCOME
    assert definition.nature == AccountNature.OPERATING
    assert definition.required is True


def test_alias_properties() -> None:
    definition = AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=("Sales", "Turnover"),
    )

    assert definition.has_aliases
    assert definition.alias_count == 2


def test_no_aliases() -> None:
    definition = AccountDefinition(
        account=Account.UNKNOWN,
        display_name="Unknown",
        statement=StatementType.UNKNOWN,
        account_type=AccountType.UNKNOWN,
        nature=AccountNature.UNKNOWN,
    )

    assert not definition.has_aliases
    assert definition.alias_count == 0