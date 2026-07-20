from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.parser.label_matcher import LabelMatcher
from titan.taxonomy.financial_knowledge_base import FinancialKnowledgeBase


def make_definition() -> AccountDefinition:
    return AccountDefinition(
        account=Account.REVENUE,
        display_name="Revenue",
        statement=StatementType.INCOME,
        account_type=AccountType.INCOME,
        nature=AccountNature.OPERATING,
        aliases=(
            "Sales",
            "Revenue From Operations",
        ),
    )


def test_match_display_name() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    matcher = LabelMatcher(kb)

    assert matcher.match("Revenue") == Account.REVENUE


def test_match_alias() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    matcher = LabelMatcher(kb)

    assert matcher.match("Sales") == Account.REVENUE


def test_unknown_label() -> None:
    kb = FinancialKnowledgeBase([make_definition()])

    matcher = LabelMatcher(kb)

    assert matcher.match("Random Account") is None