"""
Defines the nature of a financial account.

AccountNature describes the operational or financial classification
of an account independent of its AccountType.
"""

from enum import Enum


class AccountNature(str, Enum):
    """Represents the nature of a financial account."""

    CURRENT = "current"
    NON_CURRENT = "non_current"

    OPERATING = "operating"
    NON_OPERATING = "non_operating"

    INVESTING = "investing"
    FINANCING = "financing"

    TAX = "tax"

    DISCLOSURE = "disclosure"

    UNKNOWN = "unknown"

    @property
    def display_name(self) -> str:
        """Return a human-readable name."""
        return self.value.replace("_", " ").title()