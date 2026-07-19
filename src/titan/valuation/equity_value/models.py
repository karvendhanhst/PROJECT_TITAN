@dataclass(frozen=True, slots=True)
class EquityAdjustments:

    cash_and_investments: float = 0.0

    total_debt: float = 0.0

    preferred_equity: float = 0.0

    minority_interest: float = 0.0

    non_operating_assets: float = 0.0

    other_adjustments: float = 0.0