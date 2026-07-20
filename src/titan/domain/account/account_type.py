"""
Project Titan

Defines the primary accounting type for canonical financial accounts.
"""

from __future__ import annotations

from enum import Enum


class AccountType(str, Enum):
    """
    Primary accounting type.

    This classification is independent of the financial statement
    in which an account appears.
    """

    ASSET = "asset"

    LIABILITY = "liability"

    EQUITY = "equity"

    INCOME = "income"

    EXPENSE = "expense"

    CASH_FLOW = "cash_flow"

    DISCLOSURE = "disclosure"

    UNKNOWN = "unknown"

    @property
    def display_name(self) -> str:
        """Returns a human-readable display name."""

        return {
            AccountType.ASSET: "Asset",
            AccountType.LIABILITY: "Liability",
            AccountType.EQUITY: "Equity",
            AccountType.INCOME: "Income",
            AccountType.EXPENSE: "Expense",
            AccountType.CASH_FLOW: "Cash Flow",
            AccountType.DISCLOSURE: "Disclosure",
            AccountType.UNKNOWN: "Unknown",
        }[self]