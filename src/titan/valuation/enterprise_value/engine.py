from .formulas import calculate_enterprise_value
from .models import (
    EnterpriseValueRequest,
    EnterpriseValueResult,
)
from .validator import EnterpriseValueValidator


class EnterpriseValueEngine:

    def __init__(self):

        self._validator = EnterpriseValueValidator()

    def calculate(
        self,
        request: EnterpriseValueRequest,
    ) -> EnterpriseValueResult:

        self._validator.validate(request)

        enterprise_value = (
            calculate_enterprise_value(
                discounted_fcffs=request.discounted_fcffs,
                discounted_terminal_value=request.discounted_terminal_value,
            )
        )

        return EnterpriseValueResult(
            discounted_fcffs=request.discounted_fcffs,
            discounted_terminal_value=request.discounted_terminal_value,
            enterprise_value=enterprise_value,
        )