"""
===========================================================
Project Titan - Valuation Models
===========================================================

Purpose
-------
Defines the valuation result models used by the valuation
engine.

This module contains only data models.
Valuation calculations belong in the valuation package.
===========================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.core.enums import Recommendation
from titan.core.types import Money, Percentage


# ==========================================================
# Valuation Result
# ==========================================================

@dataclass(slots=True, frozen=True)
class ValuationResult:
    """
    Represents the result of a valuation.
    """

    enterprise_value: Money

    equity_value: Money

    net_debt: Money

    intrinsic_value_per_share: Money

    current_market_price: Money

    margin_of_safety: Percentage

    wacc: Percentage

    terminal_growth_rate: Percentage

    terminal_value: Money

    recommendation: Recommendation