"""
Project Titan

Validation Engine
"""

from src1.models.company import CompanyFinancials

from src1.validation.validation_result import ValidationResult


class ValidationEngine:

    def validate(
        self,
        company: CompanyFinancials
    ) -> ValidationResult:

        result = ValidationResult()

        self._validate_income(company, result)
        self._validate_balance(company, result)
        self._validate_cashflow(company, result)

        return result

    # =====================================================
    # Income Statement
    # =====================================================

    def _validate_income(
        self,
        company: CompanyFinancials,
        result: ValidationResult
    ):

        for income in company.income_statements:

            # Revenue

            if income.revenue is None:

                result.add_error(
                    "Income Statement",
                    "Revenue",
                    f"{income.year}: Revenue missing"
                )

            elif income.revenue <= 0:

                result.add_error(
                    "Income Statement",
                    "Revenue",
                    f"{income.year}: Revenue must be greater than zero"
                )

            # PAT

            if (
                income.pat is not None
                and income.revenue is not None
                and income.pat > income.revenue
            ):

                result.add_error(
                    "Income Statement",
                    "PAT",
                    f"{income.year}: PAT cannot exceed Revenue"
                )

            # EPS

            if (
                income.eps is not None
                and income.eps < 0
            ):

                result.add_warning(
                    "Income Statement",
                    "EPS",
                    f"{income.year}: Negative EPS"
                )

    # =====================================================
    # Balance Sheet
    # =====================================================

    def _validate_balance(
        self,
        company: CompanyFinancials,
        result: ValidationResult
    ):

        for balance in company.balance_sheets:

            if balance.total_assets is None:

                result.add_warning(
                    "Balance Sheet",
                    "Total Assets",
                    f"{balance.year}: Total Assets missing"
                )

            elif balance.total_assets <= 0:

                result.add_error(
                    "Balance Sheet",
                    "Total Assets",
                    f"{balance.year}: Total Assets must be greater than zero"
                )

            if (
                balance.total_equity is not None
                and balance.total_equity < 0
            ):

                result.add_warning(
                    "Balance Sheet",
                    "Equity",
                    f"{balance.year}: Negative Equity"
                )

            if (
                balance.cash is not None
                and balance.cash < 0
            ):

                result.add_warning(
                    "Balance Sheet",
                    "Cash",
                    f"{balance.year}: Negative Cash"
                )

            if (
                balance.total_debt is not None
                and balance.total_debt < 0
            ):

                result.add_error(
                    "Balance Sheet",
                    "Debt",
                    f"{balance.year}: Debt cannot be negative"
                )

    # =====================================================
    # Cash Flow
    # =====================================================

    def _validate_cashflow(
        self,
        company: CompanyFinancials,
        result: ValidationResult
    ):

        for cash in company.cashflow_statements:

            if cash.operating_cash_flow is None:

                result.add_warning(
                    "Cash Flow",
                    "Operating Cash Flow",
                    f"{cash.year}: Operating Cash Flow missing"
                )

            if (
                cash.free_cash_flow is not None
                and cash.operating_cash_flow is not None
                and cash.capex is not None
            ):

                expected = cash.operating_cash_flow - cash.capex

                if abs(expected - cash.free_cash_flow) > 1:

                    result.add_warning(
                        "Cash Flow",
                        "Free Cash Flow",
                        f"{cash.year}: FCF does not match OCF - Capex"
                    )