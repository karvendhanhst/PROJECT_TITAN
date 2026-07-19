"""
===========================================================
Project Titan - Financial Utilities
===========================================================

Reusable financial mathematics used throughout the valuation
engine.

===========================================================
"""

from typing import List


def present_value(
    cash_flow: float,
    discount_rate: float,
    year: int,
) -> float:
    """
    Present Value of a future cash flow.
    """

    return cash_flow / ((1 + discount_rate) ** year)


# ----------------------------------------------------------


def discount_cash_flows(
    cash_flows: List[float],
    discount_rate: float,
) -> List[float]:
    """
    Discount projected cash flows.
    """

    return [
        present_value(cf, discount_rate, i + 1)
        for i, cf in enumerate(cash_flows)
    ]


# ----------------------------------------------------------


def terminal_value(
    final_cash_flow: float,
    discount_rate: float,
    terminal_growth: float,
) -> float:
    """
    Gordon Growth Formula.
    """

    return (
        final_cash_flow
        * (1 + terminal_growth)
    ) / (
        discount_rate - terminal_growth
    )


# ----------------------------------------------------------


def enterprise_value(
    discounted_cashflows: List[float],
    discounted_terminal_value: float,
) -> float:
    """
    Enterprise Value.
    """

    return (
        sum(discounted_cashflows)
        + discounted_terminal_value
    )


# ----------------------------------------------------------


def equity_value(
    enterprise_value: float,
    cash: float,
    debt: float,
) -> float:
    """
    Equity Value.
    """

    return enterprise_value + cash - debt


# ----------------------------------------------------------


def intrinsic_value_per_share(
    equity: float,
    shares_outstanding: float,
) -> float:
    """
    Intrinsic Value Per Share.
    """

    if shares_outstanding == 0:
        return 0.0

    return equity / shares_outstanding