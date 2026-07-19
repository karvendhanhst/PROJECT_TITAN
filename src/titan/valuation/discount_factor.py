"""
Project Titan

Discount Factor Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class DiscountFactorYear:

    year: int
    factor: float


class DiscountFactor:

    def calculate(
        self,
        wacc: float,
        forecast_years: int
    ) -> List[DiscountFactorYear]:

        factors = []

        for year in range(1, forecast_years + 1):

            factor = 1 / ((1 + wacc) ** year)

            factors.append(

                DiscountFactorYear(

                    year=year,

                    factor=factor

                )

            )

        return factors