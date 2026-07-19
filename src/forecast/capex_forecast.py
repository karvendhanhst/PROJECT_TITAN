"""
Project Titan

Capex Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class CapexForecastYear:
    year: int
    revenue: float
    capex_percent: float
    capex: float


class CapexForecast:

    def forecast(
        self,
        revenues: List[float],
        capex_percent: float
    ) -> List[CapexForecastYear]:

        forecasts = []

        for year, revenue in enumerate(revenues, start=1):

            capex = revenue * capex_percent

            forecasts.append(
                CapexForecastYear(
                    year=year,
                    revenue=revenue,
                    capex_percent=capex_percent,
                    capex=capex
                )
            )

        return forecasts