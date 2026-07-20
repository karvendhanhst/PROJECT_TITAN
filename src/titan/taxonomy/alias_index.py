"""
Fast alias lookup for canonical accounts.
"""

from __future__ import annotations

from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition


class AliasIndex:
    """
    Maps normalized aliases to canonical accounts.
    """

    def __init__(
        self,
        definitions: list[AccountDefinition],
    ) -> None:
        self._index: dict[str, Account] = {}

        for definition in definitions:
            # Canonical display name
            self._index[
                self._normalize(definition.display_name)
            ] = definition.account

            # All aliases
            for alias in definition.aliases:
                self._index[
                    self._normalize(alias)
                ] = definition.account

    def lookup(
        self,
        label: str,
    ) -> Account | None:
        """
        Lookup a canonical account by label.
        """
        return self._index.get(self._normalize(label))

    @staticmethod
    def _normalize(text: str) -> str:
        return " ".join(text.lower().split())