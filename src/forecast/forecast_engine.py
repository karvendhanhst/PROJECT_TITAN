"""
===========================================================
Project Titan - Forecast Engine
===========================================================

Author  : Project Titan

Purpose :
Coordinates the complete financial forecasting process.

Workflow

Historical Financials
        │
        ▼
Projection Inputs
        │
        ▼
Projection Pipeline
        │
        ▼
Forecast Model

===========================================================
"""

from src.titan.models.financial_statements import FinancialStatements
from src.titan.models.historical_model import HistoricalAnalysis

from src.titan.models.forecast_model import (
    ForecastModel,
    ForecastAssumptions,
)

from src.titan.models.projection_inputs import ProjectionInputs

from src.forecast.projection_pipeline import ProjectionPipeline

from src.forecast.projections.revenue_projection import RevenueProjection
from src.forecast.projections.margin_projection import MarginProjection
from src.forecast.projections.working_capital_projection import (
    WorkingCapitalProjection,
)
from src.forecast.projections.capex_projection import (
    CapexProjection,
)
from src.forecast.projections.depreciation_projection import (
    DepreciationProjection,
)
from src.forecast.projections.cashflow_projection import (
    CashFlowProjection,
)


class ForecastEngine:
    """
    Main Forecast Engine.

    This class performs orchestration only.

    All financial calculations are delegated to
    individual projection classes.
    """

    def __init__(self):

        self.pipeline = ProjectionPipeline(

            revenue_projection=RevenueProjection(),

            margin_projection=MarginProjection(),

            working_capital_projection=WorkingCapitalProjection(),

            capex_projection=CapexProjection(),

            depreciation_projection=DepreciationProjection(),

            cashflow_projection=CashFlowProjection(),

        )

    # -----------------------------------------------------

    def run(
        self,
        financials: FinancialStatements,
        historical: HistoricalAnalysis,
        assumptions: ForecastAssumptions | None = None,
    ) -> ForecastModel:
        """
        Generate financial forecast.

        Parameters
        ----------
        financials

        historical

        assumptions

        Returns
        -------
        ForecastModel
        """

        forecast = ForecastModel()

        if assumptions is not None:
            forecast.assumptions = assumptions

        inputs = ProjectionInputs(

            financials=financials,

            historical=historical,

        )

        self.pipeline.run(

            inputs=inputs,

            forecast=forecast,

        )

        return forecast