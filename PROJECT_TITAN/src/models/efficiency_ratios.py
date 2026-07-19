"""
Project Titan

Module: Efficiency Ratios
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(slots=True)
class EfficiencyRatios:

    asset_turnover: Optional[float] = None

    inventory_days: Optional[float] = None

    receivable_days: Optional[float] = None

    payable_days: Optional[float] = None

    cash_conversion_cycle: Optional[float] = None

    fixed_asset_turnover: Optional[float] = None

    working_capital_turnover: Optional[float] = None