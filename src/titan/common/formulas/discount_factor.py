"""
Discount factor financial formulas.

This module contains pure mathematical functions used to calculate
discount factors and present values.

References
----------
- CFA Institute Curriculum
- Damodaran - Investment Valuation
"""

from __future__ import annotations

from typing import Iterable


def calculate_discount_factor(
    discount_rate: float,
    year: int,
) -> float:
    """
    Calculate the discount factor using the standard convention.

    Formula
    -------
    DF = 1 / (1 + r)^n

    Parameters
    ----------
    discount_rate : float
        Discount rate (WACC).

    year : int
        Forecast year.

    Returns
    -------
    float
        Discount factor.
    """

    return 1.0 / ((1.0 + discount_rate) ** year)


def calculate_mid_year_discount_factor(
    discount_rate: float,
    year: int,
) -> float:
    """
    Calculate the discount factor using the mid-year convention.

    Formula
    -------
    DF = 1 / (1 + r)^(n - 0.5)
    """

    return 1.0 / ((1.0 + discount_rate) ** (year - 0.5))


def calculate_present_value(
    cash_flow: float,
    discount_factor: float,
) -> float:
    """
    Calculate the present value of a cash flow.

    Formula
    -------
    PV = Cash Flow × Discount Factor
    """

    return cash_flow * discount_factor


def calculate_present_values(
    cash_flows: Iterable[float],
    discount_factors: Iterable[float],
) -> list[float]:
    """
    Calculate present values for multiple cash flows.

    Parameters
    ----------
    cash_flows : Iterable[float]

    discount_factors : Iterable[float]

    Returns
    -------
    list[float]
    """

    return [
        calculate_present_value(cf, df)
        for cf, df in zip(
            cash_flows,
            discount_factors,
            strict=True,
        )
    ]