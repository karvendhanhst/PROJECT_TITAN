"""
===========================================================
Project Titan - Ratio Engine
===========================================================

Calculates historical financial ratios.

Author : Project Titan
"""

from src1.models.historical_model import RatioMetrics


class RatioEngine:
    """Calculates historical financial ratios."""

    @staticmethod
    def safe_divide(numerator, denominator):
        """
        Safely divide two numbers.
        Returns 0.0 if denominator is zero or None.
        """
        if denominator in (0, None):
            return 0.0
        return numerator / denominator

    def run(
        self,
        revenue: float,
        gross_profit: float,
        ebitda: float,
        ebit: float,
        net_income: float,
        total_assets: float,
        fixed_assets: float,
        shareholders_equity: float,
        invested_capital: float,
        current_assets: float,
        inventory: float,
        current_liabilities: float,
        total_debt: float,
        cash: float,
        interest_expense: float,
        accounts_receivable: float,
        accounts_payable: float,
        capex: float,
        depreciation: float,
        operating_cashflow: float,
        free_cashflow: float,
        tax_expense: float,
        profit_before_tax: float,
    ) -> RatioMetrics:

        current_ratio = self.safe_divide(
            current_assets,
            current_liabilities,
        )

        quick_ratio = self.safe_divide(
            current_assets - inventory,
            current_liabilities,
        )

        debt_equity = self.safe_divide(
            total_debt,
            shareholders_equity,
        )

        net_debt = max(total_debt - cash, 0)

        return RatioMetrics(

            # Profitability
            gross_margin=self.safe_divide(gross_profit, revenue),
            ebitda_margin=self.safe_divide(ebitda, revenue),
            ebit_margin=self.safe_divide(ebit, revenue),
            net_margin=self.safe_divide(net_income, revenue),

            # Returns
            roe=self.safe_divide(
                net_income,
                shareholders_equity,
            ),

            roce=self.safe_divide(
                ebit,
                invested_capital,
            ),

            roic=self.safe_divide(
                net_income,
                invested_capital,
            ),

            # Liquidity
            current_ratio=current_ratio,
            quick_ratio=quick_ratio,

            # Leverage
            debt_equity=debt_equity,
            net_debt_ebitda=self.safe_divide(
                net_debt,
                ebitda,
            ),
            interest_coverage=self.safe_divide(
                ebit,
                interest_expense,
            ),

            # Working Capital
            receivable_days=self.safe_divide(
                accounts_receivable * 365,
                revenue,
            ),

            inventory_days=self.safe_divide(
                inventory * 365,
                revenue,
            ),

            payable_days=self.safe_divide(
                accounts_payable * 365,
                revenue,
            ),

            cash_conversion_cycle=
                self.safe_divide(accounts_receivable * 365, revenue)
                + self.safe_divide(inventory * 365, revenue)
                - self.safe_divide(accounts_payable * 365, revenue),

            # Efficiency
            asset_turnover=self.safe_divide(
                revenue,
                total_assets,
            ),

            fixed_asset_turnover=self.safe_divide(
                revenue,
                fixed_assets,
            ),

            # Cash Flow
            cfo_margin=self.safe_divide(
                operating_cashflow,
                revenue,
            ),

            fcf_margin=self.safe_divide(
                free_cashflow,
                revenue,
            ),

            # Investment
            capex_percent=self.safe_divide(
                capex,
                revenue,
            ),

            depreciation_percent=self.safe_divide(
                depreciation,
                capex,
            ),

            # Tax
            effective_tax_rate=self.safe_divide(
                tax_expense,
                profit_before_tax,
            ),
        )