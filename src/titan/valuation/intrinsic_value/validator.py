from math import isfinite

from titan.core.exceptions import ValidationError

from .models import IntrinsicValueRequest


class IntrinsicValueValidator:

    def validate(
        self,
        request: IntrinsicValueRequest,
    ) -> None:

        if not isfinite(request.equity_value):
            raise ValidationError(
                "Equity value must be finite."
            )

        if not isfinite(request.diluted_shares_outstanding):
            raise ValidationError(
                "Shares outstanding must be finite."
            )

        if request.diluted_shares_outstanding <= 0:
            raise ValidationError(
                "Shares outstanding must be greater than zero."
            )