from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EnterpriseValueRequest:
    """
    Input required to calculate Enterprise Value.
    """

    discounted_fcffs: tuple[float, ...]
    discounted_terminal_value: float


@dataclass(frozen=True, slots=True)
class EnterpriseValueResult:
    """
    Enterprise Value calculation result.
    """

    discounted_fcffs: tuple[float, ...]
    discounted_terminal_value: float
    enterprise_value: float