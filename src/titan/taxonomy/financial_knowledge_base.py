"""
Financial Knowledge Base.
"""

from __future__ import annotations

from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.taxonomy.alias_index import AliasIndex


class FinancialKnowledgeBase:
    """
    Central repository for all canonical financial accounts.
    """

    def __init__(
        self,
        definitions: list[AccountDefinition],
    ) -> None:
        self._definitions = {
            definition.account: definition
            for definition in definitions
        }

        self._alias_index = AliasIndex(definitions)

    @property
    def definitions(self) -> tuple[AccountDefinition, ...]:
        return tuple(self._definitions.values())

    def get(
        self,
        account: Account,
    ) -> AccountDefinition | None:
        """
        Retrieve an account definition.
        """
        return self._definitions.get(account)

    def lookup(
        self,
        label: str,
    ) -> Account | None:
        """
        Lookup an account from a company label.
        """
        return self._alias_index.lookup(label)

    def __contains__(
        self,
        account: Account,
    ) -> bool:
        return account in self._definitions

    def __len__(self) -> int:
        return len(self._definitions)