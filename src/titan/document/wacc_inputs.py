"""
===========================================================
Project Titan - WACC Input Models
===========================================================

Author  : Project Titan

Purpose :
Defines the external market assumptions required to
calculate the Weighted Average Cost of Capital (WACC).

These values are supplied by market data providers,
analyst assumptions, or configuration—not from the
company's financial statements.

===========================================================
"""

from dataclasses import dataclass

from titan.core.types import Money, Percentage


@dataclass(frozen=True, slots=True)
class WACCInputs:
    """
    External inputs required for WACC calculation.
    """

    # Market assumptions
    risk_free_rate: Percentage
    beta: float
    equity_risk_premium: Percentage

    # Debt assumptions
    pre_tax_cost_of_debt: Percentage

    # Capital structure (market values)
    market_value_of_equity: Money
    market_value_of_debt: Money