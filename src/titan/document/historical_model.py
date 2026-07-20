"""
===========================================================
Project Titan - Historical Financial Models
===========================================================

Author  : Project Titan
Purpose : Dataclasses used by the Historical Analysis Layer

These models are shared between:

- Growth Engine
- Ratio Engine
- Quality Engine
- Assumption Builder
- Historical Processor
- Forecast Engine

===========================================================
"""

from dataclasses import dataclass, field
from typing import List, Optional

# Import ForecastAssumptions if available.
# If your project doesn't have it yet, the fallback class below
# prevents import errors.

try:
    from src1.models.forecast_model import ForecastAssumptions
except ImportError:

    @dataclass
    class ForecastAssumptions:
        """
        Temporary fallback.

        Remove this class once ForecastAssumptions
        exists in forecast_model.py
        """
        revenue_growth: float = 0.0
        target_ebit_margin: float = 0.0
        tax_rate: float = 0.0
        capex_percent: float = 0.0
        depreciation_percent: float = 0.0
        receivable_days: float = 0.0
        inventory_days: float = 0.0
        payable_days: float = 0.0


# ==========================================================
# Growth Metrics
# ==========================================================

@dataclass
class GrowthMetrics:
    """Historical growth statistics."""

    revenue_growth: List[float] = field(default_factory=list)
    revenue_cagr: float = 0.0

    ebit_growth: List[float] = field(default_factory=list)
    ebit_cagr: float = 0.0

    ebitda_growth: List[float] = field(default_factory=list)
    ebitda_cagr: float = 0.0

    net_income_growth: List[float] = field(default_factory=list)
    net_income_cagr: float = 0.0

    eps_growth: List[float] = field(default_factory=list)
    eps_cagr: float = 0.0

    average_growth: float = 0.0
    median_growth: float = 0.0
    weighted_growth: float = 0.0
    growth_volatility: float = 0.0


# ==========================================================
# Ratio Metrics
# ==========================================================

@dataclass
class RatioMetrics:
    """Historical financial ratios."""

    # Margins
    gross_margin: float = 0.0
    ebitda_margin: float = 0.0
    ebit_margin: float = 0.0
    net_margin: float = 0.0

    # Returns
    roe: float = 0.0
    roce: float = 0.0
    roic: float = 0.0

    # Liquidity
    current_ratio: float = 0.0
    quick_ratio: float = 0.0

    # Leverage
    debt_equity: float = 0.0
    net_debt_ebitda: float = 0.0
    interest_coverage: float = 0.0

    # Working Capital
    receivable_days: float = 0.0
    inventory_days: float = 0.0
    payable_days: float = 0.0
    cash_conversion_cycle: float = 0.0

    # Efficiency
    asset_turnover: float = 0.0
    fixed_asset_turnover: float = 0.0

    # Cash Flow
    cfo_margin: float = 0.0
    fcf_margin: float = 0.0

    # Investment
    capex_percent: float = 0.0
    depreciation_percent: float = 0.0

    # Tax
    effective_tax_rate: float = 0.0


# ==========================================================
# Quality Metrics
# ==========================================================

@dataclass
class QualityMetrics:
    """Financial quality scores."""

    revenue_quality_score: float = 0.0
    margin_stability_score: float = 0.0
    cashflow_quality_score: float = 0.0
    leverage_score: float = 0.0
    working_capital_score: float = 0.0
    capital_allocation_score: float = 0.0

    overall_quality_score: float = 0.0


# ==========================================================
# Historical Analysis
# ==========================================================

@dataclass
class HistoricalAnalysis:
    """
    Complete historical analysis.

    This becomes the standard output of HistoricalProcessor.
    """

    growth: GrowthMetrics = field(default_factory=GrowthMetrics)
    ratios: RatioMetrics = field(default_factory=RatioMetrics)
    quality: QualityMetrics = field(default_factory=QualityMetrics)

    assumptions: Optional[ForecastAssumptions] = None


# ==========================================================
# End of File
# ==========================================================