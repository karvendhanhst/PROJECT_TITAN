"""
Statement Mapper

Maps raw financial statement row names to standardized names.
"""

from typing import Optional

from config.financial_dictionary import FINANCIAL_DICTIONARY


class StatementMapper:
    """
    Maps financial statement labels into standard names.
    """

    def __init__(self):
        self.dictionary = FINANCIAL_DICTIONARY

    def normalize(self, text: str) -> str:
        """
        Normalize text before comparison.
        """

        return (
            text.lower()
            .replace("_", " ")
            .replace("-", " ")
            .replace("&", "and")
            .strip()
        )

    def map_name(self, row_name: str) -> Optional[str]:
        """
        Returns standardized financial name.

        Example:

        Revenue From Operations
            ↓
        Revenue
        """

        target = self.normalize(row_name)

        for standard_name, aliases in self.dictionary.items():

            if target == self.normalize(standard_name):
                return standard_name

            for alias in aliases:

                if target == self.normalize(alias):
                    return standard_name

        return None