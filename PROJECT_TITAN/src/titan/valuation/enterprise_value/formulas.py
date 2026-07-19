"""
Enterprise Value formulas.

Pure mathematical functions.
"""

from __future__ import annotations


def calculate_enterprise_value(
    discounted_fcffs: tuple[float, ...],
    discounted_terminal_value: float,
) -> float:
    """
    Enterprise Value =
        Σ Discounted FCFF
        + Discounted Terminal Value
    """

    return (
        sum(discounted_fcffs)
        + discounted_terminal_value
    )