"""
Project Titan

Module: Profitability Ratios
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class ProfitabilityRatios:

    gross_margin: Optional[float] = None
    ebitda_margin: Optional[float] = None
    ebit_margin: Optional[float] = None
    operating_margin: Optional[float] = None
    net_margin: Optional[float] = None

    roe: Optional[float] = None
    roce: Optional[float] = None
    roic: Optional[float] = None
    roa: Optional[float] = None