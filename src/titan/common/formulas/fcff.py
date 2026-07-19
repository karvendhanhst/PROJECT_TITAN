"""
Free Cash Flow to Firm (FCFF) financial formulas.

This module contains pure financial formulas used to calculate
FCFF and its supporting components.

References
----------
- CFA Institute Curriculum
- Damodaran - Investment Valuation
"""

from __future__ import annotations


def calculate_nopat(
    ebit: float,
    tax_rate: float,
) -> float:
    """
    Calculate Net Operating Profit After Tax.

    Formula
    -------
    NOPAT = EBIT × (1 − Tax Rate)
    """

    return ebit * (1.0 - tax_rate)


def calculate_fcff(
    nopat: float,
    depreciation_and_amortization: float,
    capital_expenditure: float,
    change_in_working_capital: float,
) -> float:
    """
    Calculate Free Cash Flow to Firm.

    Formula
    -------
    FCFF =
        NOPAT
      + Depreciation & Amortization
      - Capital Expenditure
      - Change in Net Working Capital
    """

    return (
        nopat
        + depreciation_and_amortization
        - capital_expenditure
        - change_in_working_capital
    )


def calculate_reinvestment(
    capital_expenditure: float,
    depreciation_and_amortization: float,
    change_in_working_capital: float,
) -> float:
    """
    Calculate total reinvestment.

    Formula
    -------
    Reinvestment =
        CapEx
      - Depreciation
      + Change in Working Capital
    """

    return (
        capital_expenditure
        - depreciation_and_amortization
        + change_in_working_capital
    )


def calculate_reinvestment_rate(
    reinvestment: float,
    nopat: float,
) -> float:
    """
    Calculate reinvestment rate.

    Formula
    -------
    Reinvestment Rate =
        Reinvestment / NOPAT
    """

    return reinvestment / nopat