"""
Intrinsic value formulas.
"""

from __future__ import annotations


def calculate_intrinsic_value_per_share(
    equity_value: float,
    diluted_shares_outstanding: float,
) -> float:
    """
    Intrinsic Value Per Share =
        Equity Value / Diluted Shares Outstanding
    """

    return (
        equity_value
        / diluted_shares_outstanding
    )