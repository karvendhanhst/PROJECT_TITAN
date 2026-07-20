"""
Represents a parsed financial statement line item.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from titan.domain.account.account import Account


@dataclass(frozen=True, slots=True)
class LineItem:
    """
    Canonical financial statement line item.
    """

    account: Account
    original_label: str
    value: Decimal
    confidence: float = 1.0
    note_reference: str | None = None