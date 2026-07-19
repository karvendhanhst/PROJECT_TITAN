"""
===========================================================
Project Titan - Assumption Builder
===========================================================

Builds forecast assumptions automatically from
historical analysis.

Author : Project Titan
===========================================================
"""

from src1.models.historical_model import (
    GrowthMetrics,
    RatioMetrics,
    QualityMetrics,
)

from src1.models.forecast_model import ForecastAssumptions


class AssumptionBuilder:
    """
    Converts historical metrics into
    forecast assumptions.
    """

    @staticmethod
    def choose_growth(growth: GrowthMetrics) -> float:
        """
        Use weighted historical growth if available,
        otherwise CAGR.
        """

        if growth.weighted_growth > 0:
            return growth.weighted_growth

        return growth.revenue_cagr

    def run(
        self,
        growth: GrowthMetrics,
        ratios: RatioMetrics,
        quality: QualityMetrics,
    ) -> ForecastAssumptions:

        assumptions = ForecastAssumptions(

            # Growth
            revenue_growth=self.choose_growth(growth),

            # Margins
            target_ebit_margin=ratios.ebit_margin,

            # Tax
            tax_rate=ratios.effective_tax_rate,

            # Investment
            capex_percent=ratios.capex_percent,
            depreciation_percent=ratios.depreciation_percent,

            # Working Capital
            receivable_days=ratios.receivable_days,
            inventory_days=ratios.inventory_days,
            payable_days=ratios.payable_days,
        )

        return assumptions