"""
Weighted Average Cost of Capital (WACC) formulas.

This module contains pure financial formulas used in WACC
calculation. No validation is performed.

References
----------
- CFA Institute Curriculum
- Damodaran, Investment Valuation
"""

from __future__ import annotations


def calculate_cost_of_equity(
    risk_free_rate: float,
    beta: float,
    equity_risk_premium: float,
) -> float:
    """
    Calculate Cost of Equity using CAPM.

    Formula
    -------
    Cost of Equity = Risk-Free Rate + Beta × Equity Risk Premium
    """
    return risk_free_rate + (beta * equity_risk_premium)


def calculate_after_tax_cost_of_debt(
    pre_tax_cost_of_debt: float,
    tax_rate: float,
) -> float:
    """
    Calculate After-Tax Cost of Debt.

    Formula
    -------
    After-Tax Cost of Debt =
        Pre-Tax Cost of Debt × (1 − Tax Rate)
    """
    return pre_tax_cost_of_debt * (1.0 - tax_rate)


def calculate_equity_weight(
    market_value_of_equity: float,
    market_value_of_debt: float,
) -> float:
    """
    Calculate equity weight.

    Formula
    -------
    Equity Weight = E / (E + D)
    """

    total_capital = market_value_of_equity + market_value_of_debt

    return market_value_of_equity / total_capital


def calculate_debt_weight(
    market_value_of_equity: float,
    market_value_of_debt: float,
) -> float:
    """
    Calculate debt weight.

    Formula
    -------
    Debt Weight = D / (E + D)
    """

    total_capital = market_value_of_equity + market_value_of_debt

    return market_value_of_debt / total_capital


def calculate_wacc(
    cost_of_equity: float,
    after_tax_cost_of_debt: float,
    equity_weight: float,
    debt_weight: float,
) -> float:
    """
    Calculate Weighted Average Cost of Capital.

    Formula
    -------
    WACC =
        (Equity Weight × Cost of Equity)
      + (Debt Weight × After-Tax Cost of Debt)
    """

    return (
        equity_weight * cost_of_equity
        + debt_weight * after_tax_cost_of_debt
    )