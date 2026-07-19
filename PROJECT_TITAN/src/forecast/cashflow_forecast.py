"""
Project Titan

Cash Flow Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class CashFlowForecastYear:
    year: int
    ebit: float
    tax: float
    nopat: float
    depreciation: float
    capex: float
    change_working_capital: float
    fcff: float


class CashFlowForecast:

    def forecast(
        self,
        revenues: List[float],
        ebit_margin: List[float],
        tax_rate: float,
        depreciation: List[float],
        capex: List[float],
        working_capital_percent: List[float]
    ) -> List[CashFlowForecastYear]:

        forecasts = []

        previous_wc = 0.0

        for year in range(len(revenues)):

            revenue = revenues[year]

            ebit = revenue * ebit_margin[year]

            tax = ebit * tax_rate

            nopat = ebit - tax

            current_wc = revenue * working_capital_percent[year]

            change_wc = current_wc - previous_wc

            fcff = (
                nopat
                + depreciation[year]
                - capex[year]
                - change_wc
            )

            forecasts.append(
                CashFlowForecastYear(
                    year=year + 1,
                    ebit=ebit,
                    tax=tax,
                    nopat=nopat,
                    depreciation=depreciation[year],
                    capex=capex[year],
                    change_working_capital=change_wc,
                    fcff=fcff
                )
            )

            previous_wc = current_wc

        return forecasts