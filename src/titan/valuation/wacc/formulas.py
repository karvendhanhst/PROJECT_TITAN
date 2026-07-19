"""
Pure mathematical formulas for the WACC (Weighted Average Cost of Capital) module.

This module contains reusable financial formula functions.
Functions in this module:
- perform no validation
- have no side effects
- do not log
- do not raise business exceptions
"""

from __future__ import annotations


def calculate_cost_of_equity(
    risk_free_rate: float,
    beta: float,
    equity_risk_premium: float,
) -> float:
    """
    Calculate the cost of equity using the CAPM model.

    Formula:
        Re = Rf + β × ERP
    """
    return risk_free_rate + (beta * equity_risk_premium)


def calculate_after_tax_cost_of_debt(
    pre_tax_cost_of_debt: float,
    tax_rate: float,
) -> float:
    """
    Calculate the after-tax cost of debt.

    Formula:
        Rd(after tax) = Rd × (1 − Tax Rate)
    """
    return pre_tax_cost_of_debt * (1 - tax_rate)


def calculate_equity_weight(
    market_value_equity: float,
    market_value_debt: float,
) -> float:
    """
    Calculate the equity weight in the capital structure.

    Formula:
        We = E / (E + D)
    """
    total_capital = market_value_equity + market_value_debt
    return market_value_equity / total_capital


def calculate_debt_weight(
    market_value_equity: float,
    market_value_debt: float,
) -> float:
    """
    Calculate the debt weight in the capital structure.

    Formula:
        Wd = D / (E + D)
    """
    total_capital = market_value_equity + market_value_debt
    return market_value_debt / total_capital


def calculate_wacc(
    cost_of_equity: float,
    after_tax_cost_of_debt: float,
    equity_weight: float,
    debt_weight: float,
) -> float:
    """
    Calculate the Weighted Average Cost of Capital.

    Formula:
        WACC = (We × Re) + (Wd × Rd)
    """
    return (
        equity_weight * cost_of_equity
        + debt_weight * after_tax_cost_of_debt
    )