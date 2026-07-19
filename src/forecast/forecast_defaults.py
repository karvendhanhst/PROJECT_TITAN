"""
Forecast assumptions used by the DCF Engine.

All forecasting modules should read assumptions from this class.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ForecastDefaults:

    # ==============================
    # Forecast Period
    # ==============================

    forecast_years: int = 10

    # ==============================
    # Revenue
    # ==============================

    long_term_revenue_growth: float = 0.08
    revenue_growth_fade: float = 0.01

    # ==============================
    # Margins
    # ==============================

    target_ebit_margin: float = 0.25
    target_net_margin: float = 0.18

    # ==============================
    # Working Capital
    # ==============================

    receivable_days: float = 60.0
    inventory_days: float = 75.0
    payable_days: float = 45.0

    # ==============================
    # Capital Expenditure
    # ==============================

    capex_percent_of_revenue: float = 0.05

    # ==============================
    # Depreciation
    # ==============================

    depreciation_percent_capex: float = 0.80

    # ==============================
    # Tax
    # ==============================

    tax_rate: float = 0.25

    # ==============================
    # Discount Rate
    # ==============================

    wacc: float = 0.12

    # ==============================
    # Terminal Value
    # ==============================

    terminal_growth_rate: float = 0.04