"""
Canonical financial accounts used throughout Titan.

These accounts provide a standardized vocabulary for financial
statement parsing, analytics, forecasting, and valuation.
"""

from enum import Enum


class Account(str, Enum):
    """Canonical financial accounts."""

    # ---------- Income Statement ----------

    REVENUE = "revenue"
    OTHER_INCOME = "other_income"

    COST_OF_GOODS_SOLD = "cost_of_goods_sold"

    GROSS_PROFIT = "gross_profit"

    SELLING_GENERAL_ADMINISTRATIVE = "selling_general_administrative"

    RESEARCH_AND_DEVELOPMENT = "research_and_development"

    OPERATING_EXPENSES = "operating_expenses"

    OPERATING_PROFIT = "operating_profit"

    EBITDA = "ebitda"

    DEPRECIATION_AND_AMORTIZATION = "depreciation_and_amortization"

    EBIT = "ebit"

    FINANCE_COST = "finance_cost"

    PROFIT_BEFORE_TAX = "profit_before_tax"

    TAX_EXPENSE = "tax_expense"

    NET_INCOME = "net_income"

    EPS_BASIC = "eps_basic"

    EPS_DILUTED = "eps_diluted"

    # ---------- Balance Sheet ----------

    CASH_AND_EQUIVALENTS = "cash_and_equivalents"

    ACCOUNTS_RECEIVABLE = "accounts_receivable"

    INVENTORY = "inventory"

    OTHER_CURRENT_ASSETS = "other_current_assets"

    PROPERTY_PLANT_EQUIPMENT = "property_plant_equipment"

    INTANGIBLE_ASSETS = "intangible_assets"

    INVESTMENTS = "investments"

    TOTAL_ASSETS = "total_assets"

    ACCOUNTS_PAYABLE = "accounts_payable"

    SHORT_TERM_DEBT = "short_term_debt"

    OTHER_CURRENT_LIABILITIES = "other_current_liabilities"

    LONG_TERM_DEBT = "long_term_debt"

    OTHER_NON_CURRENT_LIABILITIES = "other_non_current_liabilities"

    TOTAL_LIABILITIES = "total_liabilities"

    SHARE_CAPITAL = "share_capital"

    RETAINED_EARNINGS = "retained_earnings"

    TOTAL_EQUITY = "total_equity"

    # ---------- Cash Flow ----------

    OPERATING_CASH_FLOW = "operating_cash_flow"

    CAPITAL_EXPENDITURE = "capital_expenditure"

    FREE_CASH_FLOW = "free_cash_flow"

    INVESTING_CASH_FLOW = "investing_cash_flow"

    FINANCING_CASH_FLOW = "financing_cash_flow"

    NET_CHANGE_IN_CASH = "net_change_in_cash"

    # ---------- Misc ----------

    UNKNOWN = "unknown"

    @property
    def display_name(self) -> str:
        """Return a human-readable name."""
        return self.value.replace("_", " ").title()