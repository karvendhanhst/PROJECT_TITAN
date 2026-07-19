class FinancialRepository:

    def __init__(self):
        self.income_statements = {}
        self.balance_sheets = {}
        self.cashflows = {}

    # -----------------------------
    # Income Statement
    # -----------------------------
    def add_income(self, statement):
        self.income_statements[statement.year] = statement

    def get_income(self, year):
        return self.income_statements.get(year)

    # -----------------------------
    # Balance Sheet
    # -----------------------------
    def add_balance(self, statement):
        self.balance_sheets[statement.year] = statement

    def get_balance(self, year):
        return self.balance_sheets.get(year)

    # -----------------------------
    # Cash Flow
    # -----------------------------
    def add_cashflow(self, statement):
        self.cashflows[statement.year] = statement

    def get_cashflow(self, year):
        return self.cashflows.get(year)

    # -----------------------------
    # Utility
    # -----------------------------
    def clear(self):
        self.income_statements.clear()
        self.balance_sheets.clear()
        self.cashflows.clear()

    def __repr__(self):
        return (
            f"FinancialRepository("
            f"income={len(self.income_statements)}, "
            f"balance={len(self.balance_sheets)}, "
            f"cashflow={len(self.cashflows)})"
        )