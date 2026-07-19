"""
===========================================================
Project Titan - Shared Enumerations
===========================================================

Author  : Project Titan

Purpose :
Defines shared enumerations used across the Titan framework.

Enums replace magic strings throughout the codebase,
improving readability, consistency, and type safety.

Example
-------

Instead of:

    if method == "gordon_growth":

Use:

    if method == TerminalValueMethod.GORDON_GROWTH

===========================================================
"""

from enum import Enum


# ==========================================================
# Forecast
# ==========================================================

class ForecastScenario(str, Enum):
    """
    Forecast scenario.
    """

    BASE = "base"
    BULL = "bull"
    BEAR = "bear"


# ==========================================================
# Valuation
# ==========================================================

class TerminalValueMethod(str, Enum):
    """
    Terminal value calculation method.
    """

    GORDON_GROWTH = "gordon_growth"
    EXIT_MULTIPLE = "exit_multiple"


class Recommendation(str, Enum):
    """
    Investment recommendation.
    """

    STRONG_BUY = "strong_buy"
    BUY = "buy"
    HOLD = "hold"
    SELL = "sell"
    STRONG_SELL = "strong_sell"


# ==========================================================
# Financial Statements
# ==========================================================

class FinancialStatementType(str, Enum):
    """
    Financial statement category.
    """

    INCOME_STATEMENT = "income_statement"
    BALANCE_SHEET = "balance_sheet"
    CASH_FLOW_STATEMENT = "cash_flow_statement"


# ==========================================================
# Market
# ==========================================================

class Exchange(str, Enum):
    """
    Stock exchange.
    """

    NSE = "NSE"
    BSE = "BSE"
    NASDAQ = "NASDAQ"
    NYSE = "NYSE"


class Currency(str, Enum):
    """
    Reporting currency.
    """

    INR = "INR"
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"


# ==========================================================
# Data Sources
# ==========================================================

class DataProvider(str, Enum):
    """
    Financial data provider.
    """

    YAHOO_FINANCE = "yahoo_finance"


# ==========================================================
# Company Classification
# ==========================================================

class CompanySize(str, Enum):
    """
    Company size classification.
    """

    SMALL_CAP = "small_cap"
    MID_CAP = "mid_cap"
    LARGE_CAP = "large_cap"


# ==========================================================
# Report
# ==========================================================

class ReportFormat(str, Enum):
    """
    Report export format.
    """

    PDF = "pdf"
    HTML = "html"
    DOCX = "docx"