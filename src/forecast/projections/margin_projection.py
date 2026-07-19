"""
===========================================================
Project Titan - Margin Projection
===========================================================

Author  : Project Titan

Purpose :
Projects the Income Statement using forecasted revenue and
target margin assumptions.

Responsibilities

Revenue
    ↓
Gross Profit
    ↓
EBITDA
    ↓
EBIT
    ↓
Tax
    ↓
Net Income
    ↓
EPS

===========================================================
"""

from src.titan.models.projection_inputs import ProjectionInputs
from src.titan.models.forecast_model import ForecastModel


class MarginProjection:
    """
    Projects the complete Income Statement.

    Uses projected revenue together with margin assumptions.
    """

    def run(
        self,
        inputs: ProjectionInputs,
        forecast: ForecastModel,
    ) -> ForecastModel:

        assumptions = forecast.assumptions

        revenue = forecast.income.revenue

        # --------------------------
        # Resolve Assumptions
        # --------------------------

        gross_margin = self._resolve_margin(
            assumptions.target_gross_margin,
            inputs.historical.ratios.gross_margin,
        )

        ebitda_margin = self._resolve_margin(
            assumptions.target_ebitda_margin,
            inputs.historical.ratios.ebitda_margin,
        )

        ebit_margin = self._resolve_margin(
            assumptions.target_ebit_margin,
            inputs.historical.ratios.ebit_margin,
        )

        net_margin = self._resolve_margin(
            assumptions.target_net_margin,
            inputs.historical.ratios.net_margin,
        )

        tax_rate = assumptions.tax_rate

        shares = (
            inputs.financials.balance_sheet
            .shares_outstanding[-1]
        )

        # --------------------------
        # Forecast Statement
        # --------------------------

        forecast.income.gross_margin = [
            gross_margin
        ] * len(revenue)

        forecast.income.ebitda_margin = [
            ebitda_margin
        ] * len(revenue)

        forecast.income.ebit_margin = [
            ebit_margin
        ] * len(revenue)

        forecast.income.net_margin = [
            net_margin
        ] * len(revenue)

        forecast.income.gross_profit = [
            r * gross_margin
            for r in revenue
        ]

        forecast.income.ebitda = [
            r * ebitda_margin
            for r in revenue
        ]

        forecast.income.ebit = [
            r * ebit_margin
            for r in revenue
        ]

        forecast.income.tax_expense = [
            e * tax_rate
            for e in forecast.income.ebit
        ]

        forecast.income.net_income = [
            r * net_margin
            for r in revenue
        ]

        forecast.income.eps = [
            ni / shares if shares else 0.0
            for ni in forecast.income.net_income
        ]

        return forecast

    # -------------------------------------------------

    def _resolve_margin(
        self,
        target_margin: float,
        historical_margin,
    ) -> float:
        """
        Use target margin if supplied,
        otherwise use latest historical value.
        """

        if target_margin != 0:
            return target_margin

        if historical_margin:

            return historical_margin[-1]

        return 0.0