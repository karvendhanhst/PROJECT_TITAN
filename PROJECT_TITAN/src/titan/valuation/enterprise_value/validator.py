from math import isfinite

from titan.core.exceptions import ValidationError

from .models import EnterpriseValueRequest


class EnterpriseValueValidator:

    def validate(
        self,
        request: EnterpriseValueRequest,
    ) -> None:

        if not request.discounted_fcffs:
            raise ValidationError(
                "Discounted FCFFs cannot be empty."
            )

        for value in request.discounted_fcffs:

            if not isfinite(value):
                raise ValidationError(
                    "Discounted FCFF must be finite."
                )

        if not isfinite(
            request.discounted_terminal_value
        ):
            raise ValidationError(
                "Discounted terminal value must be finite."
            )