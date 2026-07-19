"""
Financial Mapper

Converts Yahoo Finance statements into standardized
financial dictionaries.
"""

from typing import Dict

import pandas as pd

from src1.mapper.statement_mapper import StatementMapper


class FinancialMapper:

    def __init__(self):

        self.mapper = StatementMapper()

    def map_statement(self, statement: pd.DataFrame) -> Dict:

        mapped = {}

        if statement is None:
            return mapped

        if statement.empty:
            return mapped

        for row_name in statement.index:

            standard_name = self.mapper.map_name(str(row_name))

            if standard_name is None:
                continue

            values = statement.loc[row_name]

            mapped[standard_name] = values

        return mapped