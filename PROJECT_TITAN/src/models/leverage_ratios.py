"""
Project Titan

Module: Leverage Ratios
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class LeverageRatios:

    debt_equity: Optional[float] = None
    debt_assets: Optional[float] = None

    interest_coverage: Optional[float] = None

    financial_leverage: Optional[float] = None

    net_debt_ebitda: Optional[float] = None