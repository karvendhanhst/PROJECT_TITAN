import pytest

from titan.core.exceptions import (
    TitanError,
    ValidationError,
)


def test_validation_error_is_titan_error():
    assert issubclass(ValidationError, TitanError)


def test_validation_error_can_be_raised():
    with pytest.raises(ValidationError):
        raise ValidationError("Invalid request")