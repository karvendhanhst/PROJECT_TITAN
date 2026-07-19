"""
===========================================================
Project Titan - Football Field Valuation
===========================================================

Author : Project Titan
"""

from dataclasses import dataclass, field


@dataclass
class ValuationRange:

    method: str

    low: float

    base: float

    high: float


@dataclass
class FootballField:

    valuations: list[ValuationRange] = field(default_factory=list)


class FootballFieldEngine:

    def run(self, valuation_ranges: list[ValuationRange]) -> FootballField:

        valuation_ranges = sorted(
            valuation_ranges,
            key=lambda x: x.base,
        )

        return FootballField(
            valuations=valuation_ranges
        )