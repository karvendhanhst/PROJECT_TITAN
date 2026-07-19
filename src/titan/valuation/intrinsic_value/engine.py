class IntrinsicValueEngine:

    def __init__(
        self,
        validator: IntrinsicValueValidator | None = None,
    ):
        self._validator = (
            validator or IntrinsicValueValidator()
        )

    def calculate(
        self,
        request: IntrinsicValueRequest,
    ) -> IntrinsicValueResult:

        self._validator.validate(request)

        intrinsic_value = (
            calculate_intrinsic_value_per_share(
                equity_value=request.equity_value,
                diluted_shares_outstanding=request.diluted_shares_outstanding,
            )
        )

        return IntrinsicValueResult(
            equity_value=request.equity_value,
            diluted_shares_outstanding=request.diluted_shares_outstanding,
            intrinsic_value_per_share=intrinsic_value,
        )