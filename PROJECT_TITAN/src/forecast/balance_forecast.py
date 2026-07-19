"""
Project Titan

Balance Sheet Forecast Engine
"""

from dataclasses import dataclass
from typing import List


@dataclass(slots=True)
class BalanceForecastYear:

    year: int

    revenue: float

    receivables: float
    inventory: float
    cash: float
    ppe: float

    total_assets: float

    debt: float
    equity: float

    total_liabilities_equity: float


class BalanceForecast:

    def forecast(

        self,

        revenues: List[float],
        receivable_days: List[float],
        inventory_days: List[float],
        ending_ppe: List[float],

        debt: float,
        equity: float,
        cash_percent: float = 0.05

    ) -> List[BalanceForecastYear]:

        forecasts = []

        current_debt = debt
        current_equity = equity

        for year in range(len(revenues)):

            revenue = revenues[year]

            receivable = revenue * receivable_days[year] / 365

            inventory = revenue * inventory_days[year] / 365

            cash = revenue * cash_percent

            ppe = ending_ppe[year]

            total_assets = (

                cash
                + receivable
                + inventory
                + ppe

            )

            total_liabilities_equity = (

                current_debt
                + current_equity

            )

            forecasts.append(

                BalanceForecastYear(

                    year=year + 1,

                    revenue=revenue,

                    receivables=receivable,
                    inventory=inventory,
                    cash=cash,
                    ppe=ppe,

                    total_assets=total_assets,

                    debt=current_debt,
                    equity=current_equity,

                    total_liabilities_equity=total_liabilities_equity

                )

            )

            current_equity += revenue * 0.05

        return forecasts