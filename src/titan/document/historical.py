"""
===========================================================
Project Titan - Historical Financial Models
===========================================================

Purpose
-------
Defines historical financial data for a company.

This module aggregates financial statements across multiple
reporting periods and serves as the primary input for
analytics, forecasting, and valuation.
===========================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.models.company import Company
from titan.models.financial_statements import (
    BalanceSheet,
    CashFlowStatement,
    IncomeStatement,
)


@dataclass(slots=True, frozen=True)
class HistoricalFinancials:
    """
    Historical financial statements for a company.
    """

    company: Company

    income_statements: tuple[IncomeStatement, ...]
    balance_sheets: tuple[BalanceSheet, ...]
    cash_flow_statements: tuple[CashFlowStatement, ...]

    reporting_years: tuple[int, ...]

    @property
    def latest_income_statement(self) -> IncomeStatement:
        """Return the latest income statement."""
        return self.income_statements[-1]

    @property
    def latest_balance_sheet(self) -> BalanceSheet:
        """Return the latest balance sheet."""
        return self.balance_sheets[-1]

    @property
    def latest_cash_flow_statement(self) -> CashFlowStatement:
        """Return the latest cash flow statement."""
        return self.cash_flow_statements[-1]

    @property
    def years_of_history(self) -> int:
        """Number of historical reporting periods."""
        return len(self.reporting_years)