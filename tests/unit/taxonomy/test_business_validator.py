import pytest

from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.taxonomy.business_validator import BusinessValidator
from titan.taxonomy.exceptions import (
    DuplicateAccountError,
    DuplicateAliasError,
)


def make_definition(
    account: Account,
    aliases: tuple[str, ...] = (),
) -> AccountDefinition:
    return AccountDefinition(
        account=account,
        display_name=account.display_name,
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=aliases,
    )


def test_valid_definitions() -> None:
    validator = BusinessValidator()

    validator.validate(
        [
            make_definition(
                Account.REVENUE,
                ("Revenue", "Sales"),
            ),
            make_definition(
                Account.NET_INCOME,
                ("PAT",),
            ),
        ]
    )


def test_duplicate_account() -> None:
    validator = BusinessValidator()

    with pytest.raises(DuplicateAccountError):
        validator.validate(
            [
                make_definition(Account.REVENUE),
                make_definition(Account.REVENUE),
            ]
        )


def test_duplicate_alias() -> None:
    validator = BusinessValidator()

    with pytest.raises(DuplicateAliasError):
        validator.validate(
            [
                make_definition(
                    Account.REVENUE,
                    ("Sales",),
                ),
                make_definition(
                    Account.NET_INCOME,
                    ("Sales",),
                ),
            ]
        )