"""
Project Titan
Financial Statement Normalizer

Converts company-specific financial statement names into
Project Titan standard names.
"""

import re

from config.financial_dictionary import FINANCIAL_DICTIONARY


class FinancialNormalizer:

    def __init__(self):
        self.lookup = {}

        for standard_name, aliases in FINANCIAL_DICTIONARY.items():

            self.lookup[self.clean(standard_name)] = standard_name

            for alias in aliases:
                self.lookup[self.clean(alias)] = standard_name

    def clean(self, text):

        if text is None:
            return ""

        text = str(text).lower()

        # remove commas
        text = text.replace(",", "")

        # remove brackets
        text = text.replace("(", "")
        text = text.replace(")", "")

        # remove hyphen
        text = text.replace("-", " ")

        # remove special symbols
        text = re.sub(r"[^a-z0-9 ]", "", text)

        # multiple spaces
        text = " ".join(text.split())

        return text

    def normalize(self, text):

        cleaned = self.clean(text)

        if cleaned in self.lookup:
            return self.lookup[cleaned]

        return text