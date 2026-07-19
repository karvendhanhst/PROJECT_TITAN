"""
===========================================================
Project Titan - Capex Projection
===========================================================

Author  : Project Titan

Purpose :
Projects future Capital Expenditure (CapEx).

Current Method:
    CapEx = Revenue × CapEx %

Future Enhancements:
- Growth CapEx
- Maintenance CapEx
- Asset Turnover Based CapEx
- Industry Based CapEx
- Management Guidance

===========================================================
"""

from src.titan.models.projection_inputs import ProjectionInputs
from src.titan.models.forecast_model import ForecastModel


class CapexProjection:
    """
    Projects future Capital Expenditure.
    """

    def run(
        self,
        inputs: ProjectionInputs,
        forecast: ForecastModel,
    ) -> ForecastModel:

        assumptions = forecast.assumptions

        revenue = forecast.income.revenue

        capex_percent = self._resolve_capex_percent(
            assumptions.capex_percent,
            inputs.historical.assumptions.capex_percent,
        )

        forecast.cashflow.capex = [
            self._calculate_capex(
                revenue=r,
                capex_percent=capex_percent,
            )
            for r in revenue
        ]

        return forecast

    # -----------------------------------------------------

    def _resolve_capex_percent(
        self,
        target_percent: float,
        historical_percent: float,
    ) -> float:
        """
        Returns user supplied assumption if available,
        otherwise historical assumption.
        """

        if target_percent != 0:
            return target_percent

        return historical_percent

    # -----------------------------------------------------

    def _calculate_capex(
        self,
        revenue: float,
        capex_percent: float,
    ) -> float:
        """
        CapEx = Revenue × CapEx %
        """

        return revenue * capex_percent