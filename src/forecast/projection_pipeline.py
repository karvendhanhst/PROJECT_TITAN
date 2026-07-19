"""
===========================================================
Project Titan - Projection Pipeline
===========================================================

Author  : Project Titan

Purpose :
Coordinates the complete financial projection workflow.

The pipeline itself contains no financial calculations.
Each projection class performs a single responsibility.

Execution Order

Revenue
    ↓
Margins
    ↓
Working Capital
    ↓
Capex
    ↓
Depreciation
    ↓
Cash Flow

===========================================================
"""

from src.titan.models.forecast_model import ForecastModel


class ProjectionPipeline:
    """
    Executes all financial projections
    in the correct order.
    """

    def __init__(
        self,
        revenue_projection,
        margin_projection,
        working_capital_projection,
        capex_projection,
        depreciation_projection,
        cashflow_projection,
    ):
        self.revenue_projection = revenue_projection

        self.margin_projection = margin_projection

        self.working_capital_projection = (
            working_capital_projection
        )

        self.capex_projection = capex_projection

        self.depreciation_projection = (
            depreciation_projection
        )

        self.cashflow_projection = cashflow_projection

    def run(
        self,
        inputs,
        forecast: ForecastModel,
    ) -> ForecastModel:
        """
        Execute the complete projection pipeline.

        Parameters
        ----------
        inputs
            Projection inputs prepared by ForecastEngine.

        forecast
            Forecast model to populate.

        Returns
        -------
        ForecastModel
        """

        self.revenue_projection.run(
            inputs,
            forecast,
        )

        self.margin_projection.run(
            inputs,
            forecast,
        )

        self.working_capital_projection.run(
            inputs,
            forecast,
        )

        self.capex_projection.run(
            inputs,
            forecast,
        )

        self.depreciation_projection.run(
            inputs,
            forecast,
        )

        self.cashflow_projection.run(
            inputs,
            forecast,
        )

        return forecast