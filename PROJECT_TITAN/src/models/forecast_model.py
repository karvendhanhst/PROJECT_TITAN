"""
===========================================================
Project Titan - Forecast Models
===========================================================

Author  : Project Titan

Purpose :
Dataclasses used by the Forecast Layer.

These models are shared between:

- Forecast Engine
- DCF Engine
- Relative Valuation
- Reverse DCF
- Monte Carlo Simulation
- Analysis Service

===========================================================
"""

from dataclasses import dataclass, field
from typing import List


# ==========================================================
# Forecast Assumptions
# ==========================================================

@dataclass(slots=True)
class ForecastAssumptions:
    """
    Key assumptions used for financial forecasting and valuation.
    """

    # Forecast Horizon
    forecast_years: int = 5

    # Revenue
    revenue_growth: float = 0.0

    # Margins
    target_gross_margin: float = 0.0
    target_ebitda_margin: float = 0.0
    target_ebit_margin: float = 0.0
    target_net_margin: float = 0.0

    # Tax
    tax_rate: float = 0.0

    # Working Capital Drivers
    receivable_days: float = 0.0
    inventory_days: float = 0.0
    payable_days: float = 0.0

    # Capital Expenditure
    capex_percent: float = 0.0

    # Depreciation
    depreciation_percent: float = 0.0

    # Valuation Assumptions
    wacc: float = 0.10
    terminal_growth_rate: float = 0.03


# ==========================================================
# Forecast Income Statement
# ==========================================================

@dataclass(slots=True)
class ForecastIncomeStatement:
    """
    Projected Income Statement.
    """

    years: List[int] = field(default_factory=list)

    revenue: List[float] = field(default_factory=list)

    gross_profit: List[float] = field(default_factory=list)

    ebitda: List[float] = field(default_factory=list)

    ebit: List[float] = field(default_factory=list)

    interest_expense: List[float] = field(default_factory=list)

    tax_expense: List[float] = field(default_factory=list)

    net_income: List[float] = field(default_factory=list)

    eps: List[float] = field(default_factory=list)

    gross_margin: List[float] = field(default_factory=list)

    ebitda_margin: List[float] = field(default_factory=list)

    ebit_margin: List[float] = field(default_factory=list)

    net_margin: List[float] = field(default_factory=list)


# ==========================================================
# Forecast Balance Sheet
# ==========================================================

@dataclass(slots=True)
class ForecastBalanceSheet:
    """
    Projected Balance Sheet.
    """

    years: List[int] = field(default_factory=list)

    cash: List[float] = field(default_factory=list)

    receivables: List[float] = field(default_factory=list)

    inventory: List[float] = field(default_factory=list)

    payables: List[float] = field(default_factory=list)

    current_assets: List[float] = field(default_factory=list)

    current_liabilities: List[float] = field(default_factory=list)

    total_assets: List[float] = field(default_factory=list)

    debt: List[float] = field(default_factory=list)

    equity: List[float] = field(default_factory=list)

    invested_capital: List[float] = field(default_factory=list)

    shares_outstanding: List[float] = field(default_factory=list)


# ==========================================================
# Forecast Cash Flow Statement
# ==========================================================

@dataclass(slots=True)
class ForecastCashFlow:
    """
    Projected Cash Flow Statement.
    """

    years: List[int] = field(default_factory=list)

    operating_cash_flow: List[float] = field(default_factory=list)

    investing_cash_flow: List[float] = field(default_factory=list)

    financing_cash_flow: List[float] = field(default_factory=list)

    capex: List[float] = field(default_factory=list)

    depreciation: List[float] = field(default_factory=list)

    free_cash_flow: List[float] = field(default_factory=list)


# ==========================================================
# Forecast Model
# ==========================================================

@dataclass(slots=True)
class ForecastModel:
    """
    Complete projected financial statements.

    This becomes the standard output of ForecastEngine and the
    standard input for all valuation engines.
    """

    income: ForecastIncomeStatement = field(
        default_factory=ForecastIncomeStatement
    )

    balance: ForecastBalanceSheet = field(
        default_factory=ForecastBalanceSheet
    )

    cashflow: ForecastCashFlow = field(
        default_factory=ForecastCashFlow
    )

    assumptions: ForecastAssumptions = field(
        default_factory=ForecastAssumptions
    )


# ==========================================================
# End of File
# ==========================================================