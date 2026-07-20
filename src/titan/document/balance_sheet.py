"""
Project Titan

Module: Balance Sheet
Purpose: Represents one financial year's balance sheet.

Author: Project Titan
Version: 2.0
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class BalanceSheetYear:
    """
    Balance Sheet for one financial year.
    """

    year: str

    # Assets
    cash: Optional[float] = None
    receivables: Optional[float] = None
    inventory: Optional[float] = None
    other_current_assets: Optional[float] = None

    ppe: Optional[float] = None
    intangible_assets: Optional[float] = None
    investments: Optional[float] = None

    total_assets: Optional[float] = None

    # Liabilities
    trade_payables: Optional[float] = None
    other_current_liabilities: Optional[float] = None

    short_term_debt: Optional[float] = None
    long_term_debt: Optional[float] = None
    total_debt: Optional[float] = None

    lease_liabilities: Optional[float] = None

    total_liabilities: Optional[float] = None

    # Equity
    share_capital: Optional[float] = None
    reserves: Optional[float] = None
    retained_earnings: Optional[float] = None

    total_equity: Optional[float] = None