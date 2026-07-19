"""
Project Titan

Module: Valuation Ratios
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class ValuationRatios:

    eps: Optional[float] = None

    book_value_per_share: Optional[float] = None

    pe: Optional[float] = None

    pb: Optional[float] = None

    ev_ebitda: Optional[float] = None

    dividend_yield: Optional[float] = None