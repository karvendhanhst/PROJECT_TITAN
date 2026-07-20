"""
Project Titan

Module: Income Statement
Purpose: Represents one financial year's income statement.

Author: Project Titan
Version: 2.0
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class IncomeStatementYear:
    """
    Income Statement for one financial year.
    """

    year: str

    revenue: Optional[float] = None

    other_income: Optional[float] = None

    cogs: Optional[float] = None

    employee_cost: Optional[float] = None

    operating_expenses: Optional[float] = None

    ebitda: Optional[float] = None

    depreciation: Optional[float] = None

    ebit: Optional[float] = None

    finance_cost: Optional[float] = None

    pbt: Optional[float] = None

    tax: Optional[float] = None

    pat: Optional[float] = None

    eps: Optional[float] = None