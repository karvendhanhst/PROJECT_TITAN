"""
Project Titan
Financial Extractor

Converts extracted financial statement tables into
standardized Project Titan financial data.
"""

import pandas as pd

from config.data_cleaner import DataCleaner
from python.config.normalizer import FinancialNormalizer


class FinancialExtractor:

    def __init__(self):
        class FinancialExtractor:


         self.cleaner = DataCleaner()
         self.normalizer = FinancialNormalizer()

    # -------------------------------------------------
    # Convert text values to numbers
    # -------------------------------------------------

    def parse_number(self, value):

        if pd.isna(value):
            return None

        value = str(value)

        value = value.replace(",", "")
        value = value.replace("₹", "")
        value = value.replace("%", "")
        value = value.replace(" ", "")

        if value in ["", "-", "--"]:
            return None

        try:
            return float(value)
        except:
            return None

    # -------------------------------------------------
    # Extract Financial Table
    # -------------------------------------------------

    def extract(self, df):

        result = {}

        if df.empty:
            return result

        columns = list(df.columns)

        particulars_col = columns[0]

        year_columns = columns[1:]

        for _, row in df.iterrows():

            raw_name = row[particulars_col]

            standard_name = self.normalizer.normalize(raw_name)

            result[standard_name] = {}

            for year in year_columns:

                result[standard_name][str(year)] = self.parse_number(row[year])

        return result