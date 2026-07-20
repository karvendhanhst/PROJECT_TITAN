from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.taxonomy.financial_knowledge_base import FinancialKnowledgeBase


def make_definition() -> AccountDefinition:
    return AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=("Sales",),
    )


def test_lookup() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    assert kb.lookup("Sales") == Account.REVENUE


def test_get() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    assert kb.get(Account.REVENUE) is not None


def test_contains() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    assert Account.REVENUE in kb


def test_length() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    assert len(kb) == 1