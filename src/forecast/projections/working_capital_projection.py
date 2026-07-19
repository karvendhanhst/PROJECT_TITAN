"""
===========================================================
Project Titan - Working Capital Projection
===========================================================

Author  : Project Titan

Purpose :
Projects future working capital accounts using
working capital driver assumptions.

Receivables
Inventory
Payables

===========================================================
"""

from src.titan.models.projection_inputs import ProjectionInputs
from src.titan.models.forecast_model import ForecastModel


class WorkingCapitalProjection:
    """
    Projects working capital accounts.

    Receivables
        = Revenue × Receivable Days / 365

    Inventory
        = Revenue × Inventory Days / 365

    Payables
        = Revenue × Payable Days / 365
    """

    DAYS_IN_YEAR = 365

    def run(
        self,
        inputs: ProjectionInputs,
        forecast: ForecastModel,
    ) -> ForecastModel:

        assumptions = forecast.assumptions

        revenue = forecast.income.revenue

        receivable_days = self._resolve_driver(
            assumptions.receivable_days,
            inputs.historical.ratios.receivable_days,
        )

        inventory_days = self._resolve_driver(
            assumptions.inventory_days,
            inputs.historical.ratios.inventory_days,
        )

        payable_days = self._resolve_driver(
            assumptions.payable_days,
            inputs.historical.ratios.payable_days,
        )

        forecast.balance.receivables = [
            self._receivables(r, receivable_days)
            for r in revenue
        ]

        forecast.balance.inventory = [
            self._inventory(r, inventory_days)
            for r in revenue
        ]

        forecast.balance.payables = [
            self._payables(r, payable_days)
            for r in revenue
        ]

        return forecast

    # ----------------------------------------------------

    def _resolve_driver(
        self,
        assumption: float,
        historical_values,
    ) -> float:

        if assumption != 0:
            return assumption

        if historical_values:
            return historical_values[-1]

        return 0.0

    # ----------------------------------------------------

    def _receivables(
        self,
        revenue: float,
        receivable_days: float,
    ) -> float:

        return revenue * receivable_days / self.DAYS_IN_YEAR

    # ----------------------------------------------------

    def _inventory(
        self,
        revenue: float,
        inventory_days: float,
    ) -> float:

        return revenue * inventory_days / self.DAYS_IN_YEAR

    # ----------------------------------------------------

    def _payables(
        self,
        revenue: float,
        payable_days: float,
    ) -> float:

        return revenue * payable_days / self.DAYS_IN_YEAR