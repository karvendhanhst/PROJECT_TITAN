"""
Schema validation for taxonomy JSON files.
"""

from __future__ import annotations

from collections.abc import Mapping

from titan.taxonomy.exceptions import InvalidDefinitionError


class SchemaValidator:
    """
    Validates the structure of taxonomy JSON data.
    """

    REQUIRED_FIELDS = (
        "account",
        "display_name",
        "statement",
        "account_type",
        "nature",
    )

    def validate(self, data: Mapping[str, object]) -> None:
        """
        Validate that all required fields exist.
        """

        missing = [
            field
            for field in self.REQUIRED_FIELDS
            if field not in data
        ]

        if missing:
            raise InvalidDefinitionError(
                f"Missing required fields: {', '.join(missing)}"
            )