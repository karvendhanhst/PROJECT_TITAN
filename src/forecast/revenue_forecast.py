"""
Project Titan

Revenue Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class RevenueForecastYear:
    year: int
    growth_rate: float
    revenue: float


class RevenueForecast:

    def calculate_cagr(
        self,
        start_revenue: float,
        end_revenue: float,
        years: int
    ) -> float:

        if (
            start_revenue <= 0
            or end_revenue <= 0
            or years <= 0
        ):
            return 0.0

        return (end_revenue / start_revenue) ** (1 / years) - 1

    def forecast(
        self,
        latest_revenue: float,
        initial_growth: float,
        fade: float,
        forecast_years: int
    ) -> List[RevenueForecastYear]:

        forecasts = []

        revenue = latest_revenue
        growth = initial_growth

        for year in range(1, forecast_years + 1):

            revenue *= (1 + growth)

            forecasts.append(
                RevenueForecastYear(
                    year=year,
                    growth_rate=growth,
                    revenue=revenue
                )
            )

            growth = max(growth - fade, 0.02)

        return forecasts