import re

from src1.models.income_statement import IncomeStatement
from src1.models.balance_sheet import BalanceSheet
from src1.models.cashflow_statement import CashFlowStatement


class FinancialParser:

    def __init__(self):
        pass

    # -------------------------------------------------

    def parse_number(self, value):

        if value is None:
            return 0

        value = str(value)

        value = value.replace(",", "")

        value = value.replace("(", "-")

        value = value.replace(")", "")

        value = value.strip()

        if value == "":
            return 0

        try:
            return float(value)
        except:
            return 0

    # -------------------------------------------------

    def clean_label(self, text):

        text = text.lower()

        text = re.sub(r'[^a-z ]', '', text)

        return text.strip()

    # -------------------------------------------------

    def create_income_statement(self, year):

        return IncomeStatement(year=year)

    # -------------------------------------------------

    def create_balance_sheet(self, year):

        return BalanceSheet(year=year)

    # -------------------------------------------------

    def create_cashflow_statement(self, year):

        return CashFlowStatement(year=year)