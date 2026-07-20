"""
Project Titan

Domain enumeration representing the supported financial statement types.
"""

from __future__ import annotations

from enum import Enum


class StatementType(str, Enum):
    """
    Canonical financial statement types.

    These values are used throughout Titan to classify financial
    accounts, statements, and extracted data.
    """

    INCOME = "income"

    BALANCE_SHEET = "balance_sheet"

    CASH_FLOW = "cash_flow"

    EQUITY = "equity"

    NOTES = "notes"

    UNKNOWN = "unknown"

    @property
    def display_name(self) -> str:
        """
        Returns a human-readable display name.
        """

        return {
            StatementType.INCOME: "Income Statement",
            StatementType.BALANCE_SHEET: "Balance Sheet",
            StatementType.CASH_FLOW: "Cash Flow Statement",
            StatementType.EQUITY: "Statement of Changes in Equity",
            StatementType.NOTES: "Notes to Financial Statements",
            StatementType.UNKNOWN: "Unknown",
        }[self]