"""
Business validation for taxonomy definitions.
"""

from __future__ import annotations

from titan.domain.account.account_definition import AccountDefinition
from titan.taxonomy.exceptions import (
    DuplicateAccountError,
    DuplicateAliasError,
)


class BusinessValidator:
    """
    Validates business rules across AccountDefinitions.
    """

    def validate(
        self,
        definitions: list[AccountDefinition],
    ) -> None:
        self._validate_duplicate_accounts(definitions)
        self._validate_duplicate_aliases(definitions)

    def _validate_duplicate_accounts(
        self,
        definitions: list[AccountDefinition],
    ) -> None:
        seen: set[str] = set()

        for definition in definitions:
            key = definition.account.value

            if key in seen:
                raise DuplicateAccountError(
                    f"Duplicate account: {key}"
                )

            seen.add(key)

    def _validate_duplicate_aliases(
        self,
        definitions: list[AccountDefinition],
    ) -> None:
        aliases: dict[str, str] = {}

        for definition in definitions:
            for alias in definition.aliases:
                normalized = alias.strip().lower()

                previous = aliases.get(normalized)

                if previous is not None and previous != definition.account.value:
                    raise DuplicateAliasError(
                        f"Alias '{alias}' belongs to both "
                        f"{previous} and {definition.account.value}"
                    )

                aliases[normalized] = definition.account.value