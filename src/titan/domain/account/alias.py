"""
Represents an alias for a canonical financial account.
"""

from dataclasses import dataclass

from titan.domain.account.account import Account


@dataclass(frozen=True, slots=True)
class Alias:
    """
    Represents a company-specific label mapped to a canonical account.
    """

    name: str

    account: Account

    confidence: float = 1.0

    source: str = "manual"

    @property
    def normalized_name(self) -> str:
        """
        Return a normalized alias for lookups.
        """
        return " ".join(self.name.lower().split())