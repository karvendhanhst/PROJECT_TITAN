"""
===========================================================
Project Titan - Forecast Models
===========================================================

Purpose
-------
Defines the forecast data models used by the forecasting
and valuation engines.

These models contain forecast outputs only.
Forecast calculations belong in the forecasting package.
===========================================================
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.core.types import Money, Percentage


# ==========================================================
# Forecast for a Single Fiscal Year
# ==========================================================

@dataclass(slots=True, frozen=True)
class ForecastYear:
    """
    Forecasted financial data for a single fiscal year.
    """

    fiscal_year: int

    revenue: Money
    operating_income: Money
    net_income: Money

    operating_margin: Percentage
    tax_rate: Percentage

    depreciation_amortization: Money
    capital_expenditure: Money

    working_capital: Money

    operating_cash_flow: Money
    free_cash_flow: Money


# ==========================================================
# Complete Forecast
# ==========================================================

@dataclass(slots=True, frozen=True)
class ForecastResult:
    """
    Multi-year financial forecast.
    """

    forecast_years: tuple[ForecastYear, ...]

    terminal_growth_rate: Percentage

    @property
    def forecast_period(self) -> int:
        """
        Number of forecast years.
        """
        return len(self.forecast_years)

    @property
    def latest_forecast(self) -> ForecastYear:
        """
        Latest forecast year.
        """
        return self.forecast_years[-1]