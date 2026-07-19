"""
Project Titan

Margin Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class MarginForecastYear:
    year: int
    gross_margin: float
    ebitda_margin: float
    ebit_margin: float
    net_margin: float


class MarginForecast:

    def forecast(
        self,
        gross_margin: float,
        ebitda_margin: float,
        ebit_margin: float,
        net_margin: float,
        forecast_years: int,
        fade: float = 0.002
    ) -> List[MarginForecastYear]:

        forecasts = []

        gm = gross_margin
        em = ebitda_margin
        ebit = ebit_margin
        nm = net_margin

        for year in range(1, forecast_years + 1):

            forecasts.append(
                MarginForecastYear(
                    year=year,
                    gross_margin=gm,
                    ebitda_margin=em,
                    ebit_margin=ebit,
                    net_margin=nm
                )
            )

            gm = max(gm - fade, 0.30)
            em = max(em - fade, 0.15)
            ebit = max(ebit - fade, 0.10)
            nm = max(nm - fade, 0.08)

        return forecasts