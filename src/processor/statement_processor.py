import pandas as pd

from src1.parser.financial_parser import FinancialParser
from src1.mapper.financial_mapper import FinancialMapper
from src.repository.financial_repository import FinancialRepository


class StatementProcessor:

    def __init__(self):

        self.parser = FinancialParser()

        self.mapper = FinancialMapper()

        self.repository = FinancialRepository()

    # -------------------------------------------------

    def process_income_statement(self, df, year):

        statement = self.parser.create_income_statement(year)

        for _, row in df.iterrows():

            label = str(row.iloc[0])

            value = row.iloc[-1]

            field = self.mapper.find_income_field(label)

            if field:

                setattr(
                    statement,
                    field,
                    self.parser.parse_number(value)
                )

        self.repository.add_income(statement)

        return statement

    # -------------------------------------------------

    def process_balance_sheet(self, df, year):

        statement = self.parser.create_balance_sheet(year)

        for _, row in df.iterrows():

            label = str(row.iloc[0])

            value = row.iloc[-1]

            field = self.mapper.find_balance_field(label)

            if field:

                setattr(
                    statement,
                    field,
                    self.parser.parse_number(value)
                )

        self.repository.add_balance(statement)

        return statement

    # -------------------------------------------------

    def process_cashflow(self, df, year):

        statement = self.parser.create_cashflow_statement(year)

        for _, row in df.iterrows():

            label = str(row.iloc[0])

            value = row.iloc[-1]

            field = self.mapper.find_cashflow_field(label)

            if field:

                setattr(
                    statement,
                    field,
                    self.parser.parse_number(value)
                )

        self.repository.add_cashflow(statement)

        return statement