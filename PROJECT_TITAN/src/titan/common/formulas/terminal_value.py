"""
Terminal Value financial formulas.

This module contains pure financial calculations for terminal value
estimation. Functions are deterministic, side-effect free, and perform
no validation.

References
----------
- Damodaran, Aswath – Investment Valuation
- CFA Institute Curriculum
"""

from __future__ import annotations


def gordon_growth(
    final_year_fcff: float,
    discount_rate: float,
    terminal_growth_rate: float,
) -> float:
    """
    Calculate terminal value using the Gordon Growth Model.

    Formula
    -------
    TV = FCFF_(n+1) / (WACC - g)

    where

    FCFF_(n+1) = FCFF_n × (1 + g)

    Parameters
    ----------
    final_year_fcff : float
        FCFF of the final forecast year.

    discount_rate : float
        Discount rate (WACC).

    terminal_growth_rate : float
        Perpetual growth rate.

    Returns
    -------
    float
        Terminal Value.
    """

    next_year_fcff = final_year_fcff * (1.0 + terminal_growth_rate)

    return next_year_fcff / (
        discount_rate - terminal_growth_rate
    )


def exit_multiple(
    final_year_ebitda: float,
    exit_multiple: float,
) -> float:
    """
    Calculate terminal value using the Exit Multiple Method.

    Formula
    -------
    TV = EBITDA × Exit Multiple

    Parameters
    ----------
    final_year_ebitda : float
        EBITDA in the final forecast year.

    exit_multiple : float
        EV / EBITDA multiple.

    Returns
    -------
    float
        Terminal Value.
    """

    return final_year_ebitda * exit_multiple