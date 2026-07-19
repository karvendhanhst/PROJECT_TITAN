"""
Project Titan

Module: Company
Purpose: Aggregate root for all company financial information.
"""

from dataclasses import dataclass, field
from typing import List, Optional

from src.models.metadata import Metadata
from src.models.income_statement import IncomeStatementYear
from src.models.balance_sheet import BalanceSheetYear
from src.models.cashflow_statement import CashFlowStatementYear
from src.models.company_ratios import CompanyRatios


@dataclass(slots=True)
class CompanyFinancials:
    """
    Aggregate root representing one company's complete financial data.
    """

    metadata: Metadata = field(default_factory=Metadata)

    income_statements: List[IncomeStatementYear] = field(default_factory=list)

    balance_sheets: List[BalanceSheetYear] = field(default_factory=list)

    cashflow_statements: List[CashFlowStatementYear] = field(default_factory=list)

    ratios: CompanyRatios = field(default_factory=CompanyRatios)

    forecast: Optional[object] = None

    valuation: Optional[object] = None

    research: Optional[object] = None