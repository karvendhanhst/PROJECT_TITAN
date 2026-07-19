"""
============================================================
PROJECT TITAN
Module : Yahoo Finance Mappings
Version : 1.0
Author : Karvendhan G
============================================================

This module contains mappings between Yahoo Finance financial
statement row names and Project Titan's internal financial model.

Purpose
-------
- Keep provider-specific names outside business logic.
- Simplify StatementBuilder.
- Make it easy to support multiple providers in future.
"""

# ==========================================================
# Income Statement
# ==========================================================

INCOME_MAPPING = {
    "Total Revenue": "revenue",
    "Gross Profit": "gross_profit",
    "EBITDA": "ebitda",
    "EBIT": "ebit",
    "Operating Income": "ebit",
    "Net Income": "net_income",
    "Diluted EPS": "eps",
    "Basic EPS": "eps",
    "Interest Expense": "interest_expense",
    "Tax Provision": "tax_expense",
}

# ==========================================================
# Balance Sheet
# ==========================================================

BALANCE_MAPPING = {
    "Cash And Cash Equivalents": "cash",
    "Cash Cash Equivalents And Short Term Investments": "cash",
    "Total Debt": "debt",
    "Long Term Debt": "debt",
    "Stockholders Equity": "equity",
    "Common Stock Equity": "equity",
    "Total Assets": "total_assets",
    "Current Assets": "current_assets",
    "Current Liabilities": "current_liabilities",
    "Inventory": "inventory",
    "Receivables": "receivables",
    "Accounts Receivable": "receivables",
    "Accounts Payable": "payables",
}

# ==========================================================
# Cash Flow Statement
# ==========================================================

CASHFLOW_MAPPING = {
    "Operating Cash Flow": "operating_cash_flow",
    "Cash Flow From Continuing Operating Activities": "operating_cash_flow",
    "Investing Cash Flow": "investing_cash_flow",
    "Cash Flow From Continuing Investing Activities": "investing_cash_flow",
    "Financing Cash Flow": "financing_cash_flow",
    "Cash Flow From Continuing Financing Activities": "financing_cash_flow",
    "Capital Expenditure": "capex",
    "Depreciation": "depreciation",
    "Depreciation And Amortization": "depreciation",
    "Free Cash Flow": "free_cash_flow",
}

# ==========================================================
# Company Profile
# ==========================================================

PROFILE_MAPPING = {
    "longName": "name",
    "sector": "sector",
    "industry": "industry",
    "country": "country",
    "currency": "currency",
    "exchange": "exchange",
}

# ==========================================================
# Market Data
# ==========================================================

MARKET_MAPPING = {
    "currentPrice": "current_price",
    "marketCap": "market_cap",
    "enterpriseValue": "enterprise_value",
    "sharesOutstanding": "shares_outstanding",
    "beta": "beta",
    "fiftyTwoWeekHigh": "week_52_high",
    "fiftyTwoWeekLow": "week_52_low",
}

# ==========================================================
# Historical Price Columns
# ==========================================================

PRICE_MAPPING = {
    "Open": "open",
    "High": "high",
    "Low": "low",
    "Close": "close",
    "Volume": "volume",
}

# ==========================================================
# Supported Providers
# ==========================================================

SUPPORTED_PROVIDER = "Yahoo Finance"

SUPPORTED_VERSION = "1.0"