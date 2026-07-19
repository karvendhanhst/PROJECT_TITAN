"""
Project Titan

Module: Company Repository
Purpose: Single source of truth for CompanyFinancials.

Author: Project Titan
Version: 2.0
"""

from typing import Optional

from src1.models.company import CompanyFinancials


class CompanyRepository:
    """
    Repository for storing and accessing one company's
    financial information.
    """

    def __init__(self):

        self._company = CompanyFinancials()

    # -------------------------------------------------

    def get_company(self) -> CompanyFinancials:
        return self._company

    # -------------------------------------------------

    def set_company(self, company: CompanyFinancials):

        self._company = company

    # -------------------------------------------------

    def clear(self):

        self._company = CompanyFinancials()

    # -------------------------------------------------

    @property
    def metadata(self):

        return self._company.metadata

    @property
    def income_statements(self):

        return self._company.income_statements

    @property
    def balance_sheets(self):

        return self._company.balance_sheets

    @property
    def cashflow_statements(self):

        return self._company.cashflow_statements