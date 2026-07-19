"""
Project Titan

Module: Ratio Engine
Purpose: Calculate financial ratios.

Author: Project Titan
Version: 2.0
"""

from src.titan.models.company import CompanyFinancials


class RatioEngine:

    def run(self, company: CompanyFinancials) -> CompanyFinancials:
        """
        Populate company.ratios from historical financial statements.
        """

        if not company.income_statements:
            return company

        income = company.income_statements[-1]
        balance = company.balance_sheets[-1]

        # -----------------------------
        # Profitability
        # -----------------------------

        if income.revenue and income.pat:

            company.ratios.profitability.net_margin = (
                income.pat / income.revenue
            ) * 100

        if balance.total_equity and income.pat:

            company.ratios.profitability.roe = (
                income.pat / balance.total_equity
            ) * 100

        return company