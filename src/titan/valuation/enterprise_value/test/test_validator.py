import pytest

from titan.core.exceptions import ValidationError
from titan.valuation.enterprise_value.models import (
    EnterpriseValueRequest,
)
from titan.valuation.enterprise_value.validator import (
    EnterpriseValueValidator,
)


def test_empty_fcff():

    validator = EnterpriseValueValidator()

    with pytest.raises(ValidationError):

        validator.validate(
            EnterpriseValueRequest(
                discounted_fcffs=(),
                discounted_terminal_value=100,
            )
        )