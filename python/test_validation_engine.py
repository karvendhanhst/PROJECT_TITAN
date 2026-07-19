from src1.validation.validation_engine import ValidationEngine

from src1.models.company import CompanyFinancials
from src1.models.metadata import Metadata
from src1.models.income_statement import IncomeStatementYear
from src1.models.balance_sheet import BalanceSheetYear
from src1.models.cashflow_statement import CashFlowStatementYear


company = CompanyFinancials()

company.metadata = Metadata(
    company_name="Infosys"
)

# =====================================================
# Income Statement
# =====================================================

income = IncomeStatementYear(
    year="FY2025"
)

income.revenue = 1000
income.pat = 1500
income.eps = -10

company.income_statements.append(income)

# =====================================================
# Balance Sheet
# =====================================================

balance = BalanceSheetYear(
    year="FY2025"
)

balance.total_assets = 500
balance.total_equity = -20
balance.cash = -5
balance.total_debt = 100

company.balance_sheets.append(balance)

# =====================================================
# Cash Flow
# =====================================================

cash = CashFlowStatementYear(
    year="FY2025"
)

cash.operating_cash_flow = 100
cash.capex = 20
cash.free_cash_flow = 60

company.cashflow_statements.append(cash)

# =====================================================
# Run Validation
# =====================================================

engine = ValidationEngine()

result = engine.validate(company)

# =====================================================
# Output
# =====================================================

print("=" * 70)
print("VALID :", result.valid)

print()

print("ERRORS")

for error in result.errors:
    print(error)

print()

print("WARNINGS")

for warning in result.warnings:
    print(warning)

print("=" * 70)