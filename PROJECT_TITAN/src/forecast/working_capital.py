"""
Project Titan

Working Capital Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class WorkingCapitalForecastYear:
    year: int
    receivable_days: float
    inventory_days: float
    payable_days: float
    working_capital_percent: float


class WorkingCapitalForecast:

    def forecast(
        self,
        receivable_days: float,
        inventory_days: float,
        payable_days: float,
        forecast_years: int,
        fade: float = 1.0
    ) -> List[WorkingCapitalForecastYear]:

        forecasts = []

        rd = receivable_days
        inv = inventory_days
        pd = payable_days

        for year in range(1, forecast_years + 1):

            wc_percent = (rd + inv - pd) / 365

            forecasts.append(
                WorkingCapitalForecastYear(
                    year=year,
                    receivable_days=rd,
                    inventory_days=inv,
                    payable_days=pd,
                    working_capital_percent=wc_percent
                )
            )

            rd = max(rd - fade, 30)
            inv = max(inv - fade, 20)
            pd = min(pd + fade, 90)

        return forecasts