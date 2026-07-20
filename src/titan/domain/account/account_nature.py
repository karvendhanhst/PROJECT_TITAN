"""
Project Titan

Defines the operational nature of a financial account.
"""

from __future__ import annotations

from enum import Enum


class AccountNature(str, Enum):
    """
    Describes how an account behaves within financial reporting.
    """

    CURRENT = "current"

    NON_CURRENT = "non_current"

    OPERATING = "operating"

    NON_OPERATING = "non_operating"

    FINANCING = "financing"

    INVESTING = "investing"

    TAX = "tax"

    EXTRAORDINARY = "extraordinary"

    DISCLOSURE = "disclosure"

    UNKNOWN = "unknown"

    @property
    def display_name(self) -> str:
        return self.value.replace("_", " ").title()