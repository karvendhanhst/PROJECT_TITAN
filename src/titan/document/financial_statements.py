"""
===========================================================
Project Titan - Financial Statement Models
===========================================================

Purpose
-------
Defines strongly typed financial statement models used
throughout the valuation pipeline.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


# ==========================================================
# Base Statement
# ==========================================================

@dataclass(slots=True, frozen=True)
class FinancialStatement:
    """
    Base class for all financial statements.
    """

    fiscal_year: int
    period_end: date
    currency: str


# ==========================================================
# Income Statement
# ==========================================================

@dataclass(slots=True, frozen=True)
class IncomeStatement(FinancialStatement):

    revenue: float

    cost_of_goods_sold: float

    gross_profit: float

    operating_expenses: float

    depreciation_amortization: float

    operating_income: float

    interest_expense: float

    pretax_income: float

    income_tax: float

    net_income: float

    eps: float | None = None


# ==========================================================
# Balance Sheet
# ==========================================================

@dataclass(slots=True, frozen=True)
class BalanceSheet(FinancialStatement):

    cash_and_equivalents: float

    accounts_receivable: float

    inventory: float

    other_current_assets: float

    total_current_assets: float

    property_plant_equipment: float

    intangible_assets: float

    goodwill: float

    other_non_current_assets: float

    total_assets: float

    accounts_payable: float

    short_term_debt: float

    other_current_liabilities: float

    total_current_liabilities: float

    long_term_debt: float

    other_non_current_liabilities: float

    total_liabilities: float

    share_capital: float

    retained_earnings: float

    total_equity: float


# ==========================================================
# Cash Flow Statement
# ==========================================================

@dataclass(slots=True, frozen=True)
class CashFlowStatement(FinancialStatement):

    operating_cash_flow: float

    capital_expenditure: float

    investing_cash_flow: float

    financing_cash_flow: float

    free_cash_flow: float

    net_change_in_cash: float