from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class IntrinsicValueRequest:
    """
    Request model for intrinsic value calculation.
    """

    equity_value: float
    diluted_shares_outstanding: float


@dataclass(frozen=True, slots=True)
class IntrinsicValueResult:
    """
    Result model for intrinsic value calculation.
    """

    equity_value: float
    diluted_shares_outstanding: float
    intrinsic_value_per_share: float