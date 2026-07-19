def calculate_equity_value(

    enterprise_value: float,

    adjustments: EquityAdjustments,

) -> float:

    return (

        enterprise_value

        + adjustments.cash_and_investments

        - adjustments.total_debt

        - adjustments.preferred_equity

        - adjustments.minority_interest

        + adjustments.non_operating_assets

        - adjustments.other_adjustments

    )