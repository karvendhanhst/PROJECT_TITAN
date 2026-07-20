import pytest

from titan.taxonomy.exceptions import InvalidDefinitionError
from titan.taxonomy.schema_validator import SchemaValidator


def test_valid_schema() -> None:
    validator = SchemaValidator()

    validator.validate(
        {
            "account": "revenue",
            "display_name": "Revenue",
            "statement": "income",
            "account_type": "income",
            "nature": "operating",
        }
    )


def test_missing_required_field() -> None:
    validator = SchemaValidator()

    with pytest.raises(InvalidDefinitionError):
        validator.validate(
            {
                "account": "revenue",
                "display_name": "Revenue",
            }
        )