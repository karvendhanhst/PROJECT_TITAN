"""
Project Titan

Depreciation Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class DepreciationForecastYear:
    year: int
    beginning_ppe: float
    depreciation_rate: float
    depreciation: float
    ending_ppe: float


class DepreciationForecast:

    def forecast(
        self,
        beginning_ppe: float,
        capex: List[float],
        depreciation_rate: float,
    ) -> List[DepreciationForecastYear]:

        forecasts = []

        ppe = beginning_ppe

        for year, annual_capex in enumerate(capex, start=1):

            depreciation = ppe * depreciation_rate

            ending_ppe = (
                ppe
                + annual_capex
                - depreciation
            )

            forecasts.append(
                DepreciationForecastYear(
                    year=year,
                    beginning_ppe=ppe,
                    depreciation_rate=depreciation_rate,
                    depreciation=depreciation,
                    ending_ppe=ending_ppe,
                )
            )

            ppe = ending_ppe

        return forecasts