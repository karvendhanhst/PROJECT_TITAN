"""
Project Titan

Module: Cash Flow Statement
Purpose: Represents one financial year's cash flow statement.

Author: Project Titan
Version: 2.0
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class CashFlowStatementYear:
    """
    Cash Flow Statement for one financial year.
    """

    year: str

    operating_cash_flow: Optional[float] = None

    investing_cash_flow: Optional[float] = None

    financing_cash_flow: Optional[float] = None

    capex: Optional[float] = None

    free_cash_flow: Optional[float] = None

    opening_cash: Optional[float] = None

    closing_cash: Optional[float] = None

    net_change_in_cash: Optional[float] = None