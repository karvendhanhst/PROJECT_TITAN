"""
Project Titan

Canonical financial accounts used throughout Titan.
"""

from __future__ import annotations

from enum import Enum


class Account(str, Enum):
    """
    Canonical financial accounts.

    These identifiers remain stable regardless of how companies
    label financial statement line items.
    """

    # ------------------------------------------------------------------
    # Income Statement
    # ------------------------------------------------------------------

    REVENUE = "REVENUE"

    OTHER_OPERATING_INCOME = "OTHER_OPERATING_INCOME"

    OTHER_INCOME = "OTHER_INCOME"

    COST_OF_GOODS_SOLD = "COST_OF_GOODS_SOLD"

    EMPLOYEE_BENEFITS = "EMPLOYEE_BENEFITS"

    DEPRECIATION_AND_AMORTIZATION = (
        "DEPRECIATION_AND_AMORTIZATION"
    )

    FINANCE_COST = "FINANCE_COST"

    OPERATING_EXPENSES = "OPERATING_EXPENSES"

    EBITDA = "EBITDA"

    EBIT = "EBIT"

    PROFIT_BEFORE_TAX = "PROFIT_BEFORE_TAX"

    TAX_EXPENSE = "TAX_EXPENSE"

    NET_INCOME = "NET_INCOME"

    EARNINGS_PER_SHARE_BASIC = (
        "EARNINGS_PER_SHARE_BASIC"
    )

    EARNINGS_PER_SHARE_DILUTED = (
        "EARNINGS_PER_SHARE_DILUTED"
    )
        # ------------------------------------------------------------------
    # Balance Sheet - Assets
    # ------------------------------------------------------------------

    CASH_AND_CASH_EQUIVALENTS = (
        "CASH_AND_CASH_EQUIVALENTS"
    )

    SHORT_TERM_INVESTMENTS = (
        "SHORT_TERM_INVESTMENTS"
    )

    TRADE_RECEIVABLES = "TRADE_RECEIVABLES"

    INVENTORIES = "INVENTORIES"

    OTHER_CURRENT_ASSETS = (
        "OTHER_CURRENT_ASSETS"
    )

    PROPERTY_PLANT_AND_EQUIPMENT = (
        "PROPERTY_PLANT_AND_EQUIPMENT"
    )

    RIGHT_OF_USE_ASSETS = (
        "RIGHT_OF_USE_ASSETS"
    )

    INTANGIBLE_ASSETS = (
        "INTANGIBLE_ASSETS"
    )

    GOODWILL = "GOODWILL"

    INVESTMENT_PROPERTY = (
        "INVESTMENT_PROPERTY"
    )

    LONG_TERM_INVESTMENTS = (
        "LONG_TERM_INVESTMENTS"
    )

    DEFERRED_TAX_ASSETS = (
        "DEFERRED_TAX_ASSETS"
    )

    OTHER_NON_CURRENT_ASSETS = (
        "OTHER_NON_CURRENT_ASSETS"
    )

    TOTAL_ASSETS = "TOTAL_ASSETS"

    # ------------------------------------------------------------------
    # Balance Sheet - Equity
    # ------------------------------------------------------------------

    SHARE_CAPITAL = "SHARE_CAPITAL"

    OTHER_EQUITY = "OTHER_EQUITY"

    RETAINED_EARNINGS = (
        "RETAINED_EARNINGS"
    )

    TOTAL_EQUITY = "TOTAL_EQUITY"

    # ------------------------------------------------------------------
    # Balance Sheet - Liabilities
    # ------------------------------------------------------------------

    SHORT_TERM_BORROWINGS = (
        "SHORT_TERM_BORROWINGS"
    )

    LONG_TERM_BORROWINGS = (
        "LONG_TERM_BORROWINGS"
    )

    LEASE_LIABILITIES = (
        "LEASE_LIABILITIES"
    )

    TRADE_PAYABLES = "TRADE_PAYABLES"

    PROVISIONS = "PROVISIONS"

    DEFERRED_TAX_LIABILITIES = (
        "DEFERRED_TAX_LIABILITIES"
    )

    OTHER_CURRENT_LIABILITIES = (
        "OTHER_CURRENT_LIABILITIES"
    )

    OTHER_NON_CURRENT_LIABILITIES = (
        "OTHER_NON_CURRENT_LIABILITIES"
    )

    TOTAL_LIABILITIES = (
        "TOTAL_LIABILITIES"
    )

    TOTAL_EQUITY_AND_LIABILITIES = (
        "TOTAL_EQUITY_AND_LIABILITIES"
    )
    