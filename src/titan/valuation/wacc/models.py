"""
Data models for the WACC (Weighted Average Cost of Capital) module.

This module defines immutable request and result models used throughout
the WACC calculation process. These models contain data only and perform
no validation or business logic.
"""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class WACCRequest:
    """
    Input required to calculate the Weighted Average Cost of Capital (WACC).

    Attributes:
        risk_free_rate:
            Risk-free rate expressed as a decimal (e.g. 0.07 for 7%).

        beta:
            Levered equity beta.

        equity_risk_premium:
            Expected market equity risk premium.

        pre_tax_cost_of_debt:
            Cost of debt before tax.

        tax_rate:
            Corporate tax rate expressed as a decimal.

        market_value_equity:
            Market value of equity.

        market_value_debt:
            Market value of debt.
    """

    risk_free_rate: float
    beta: float
    equity_risk_premium: float
    pre_tax_cost_of_debt: float
    tax_rate: float
    market_value_equity: float
    market_value_debt: float


@dataclass(frozen=True, slots=True)
class WACCResult:
    """
    Result of the WACC calculation.

    Attributes:
        cost_of_equity:
            Cost of equity calculated using CAPM.

        after_tax_cost_of_debt:
            Cost of debt after tax adjustment.

        equity_weight:
            Weight of equity in the capital structure.

        debt_weight:
            Weight of debt in the capital structure.

        wacc:
            Final weighted average cost of capital.
    """

    cost_of_equity: float
    after_tax_cost_of_debt: float
    equity_weight: float
    debt_weight: float
    wacc: float