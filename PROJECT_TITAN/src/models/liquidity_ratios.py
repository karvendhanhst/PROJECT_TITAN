"""
Project Titan

Module: Liquidity Ratios
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class LiquidityRatios:

    current_ratio: Optional[float] = None
    quick_ratio: Optional[float] = None
    cash_ratio: Optional[float] = None

    working_capital: Optional[float] = None