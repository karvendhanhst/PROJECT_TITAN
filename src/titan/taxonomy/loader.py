from __future__ import annotations

import json
from pathlib import Path

from titan.domain.account.account import Account
from titan.domain.account.account_definition import AccountDefinition
from titan.domain.account.account_nature import AccountNature
from titan.domain.account.account_type import AccountType
from titan.domain.account.statement_type import StatementType
from titan.taxonomy.business_validator import BusinessValidator
from titan.taxonomy.exceptions import TaxonomyLoadError
from titan.taxonomy.financial_knowledge_base import FinancialKnowledgeBase
from titan.taxonomy.schema_validator import SchemaValidator


class TaxonomyLoader:
    """
    Loads a FinancialKnowledgeBase from taxonomy JSON files.
    """

    def __init__(
        self,
        schema_validator: SchemaValidator | None = None,
        business_validator: BusinessValidator | None = None,
    ) -> None:
        self._schema_validator = schema_validator or SchemaValidator()
        self._business_validator = (
            business_validator or BusinessValidator()
        )

    def load_directory(
        self,
        directory: Path,
    ) -> FinancialKnowledgeBase:
        if not directory.exists():
            raise TaxonomyLoadError(
                f"Directory does not exist: {directory}"
            )

        definitions: list[AccountDefinition] = []

        for file in sorted(directory.rglob("*.json")):
            definitions.append(self.load_file(file))

        self._business_validator.validate(definitions)

        return FinancialKnowledgeBase(definitions)

    def load_file(
        self,
        path: Path,
    ) -> AccountDefinition:
        try:
            with path.open(
                "r",
                encoding="utf-8",
            ) as fp:
                data = json.load(fp)

        except Exception as exc:
            raise TaxonomyLoadError(str(exc)) from exc

        self._schema_validator.validate(data)

        return AccountDefinition(
            account=Account(data["account"]),
            display_name=data["display_name"],
            statement=StatementType(data["statement"]),
            account_type=AccountType(data["account_type"]),
            nature=AccountNature(data["nature"]),
            aliases=tuple(data.get("aliases", ())),
            required=data.get("required", False),
            parent=None,
            description=data.get("description", ""),
        )