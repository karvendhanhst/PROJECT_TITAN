"""
===========================================================
Project Titan - Quality Engine
===========================================================

Calculates financial quality scores.

Author : Project Titan
"""

from src1.models.historical_model import (
    GrowthMetrics,
    RatioMetrics,
    QualityMetrics,
)


class QualityEngine:
    """Calculates financial quality scores."""

    @staticmethod
    def _score(value, excellent, good):
        """
        Convert a metric into a score (0-100).
        """
        if value >= excellent:
            return 100.0
        elif value >= good:
            return 75.0
        elif value > 0:
            return 50.0
        return 25.0

    def run(
        self,
        growth: GrowthMetrics,
        ratios: RatioMetrics,
    ) -> QualityMetrics:

        # ----------------------------
        # Revenue Quality
        # ----------------------------
        revenue_quality = self._score(
            growth.revenue_cagr,
            excellent=0.15,
            good=0.08,
        )

        # ----------------------------
        # Margin Stability
        # ----------------------------
        margin_quality = self._score(
            ratios.ebit_margin,
            excellent=0.20,
            good=0.10,
        )

        # ----------------------------
        # Cash Flow Quality
        # ----------------------------
        cashflow_quality = self._score(
            ratios.fcf_margin,
            excellent=0.15,
            good=0.08,
        )

        # ----------------------------
        # Leverage
        # Lower Debt/Equity is better
        # ----------------------------
        if ratios.debt_equity <= 0.30:
            leverage_score = 100.0
        elif ratios.debt_equity <= 0.60:
            leverage_score = 75.0
        elif ratios.debt_equity <= 1.00:
            leverage_score = 50.0
        else:
            leverage_score = 25.0

        # ----------------------------
        # Working Capital
        # Lower CCC is better
        # ----------------------------
        if ratios.cash_conversion_cycle <= 30:
            working_capital_score = 100.0
        elif ratios.cash_conversion_cycle <= 60:
            working_capital_score = 75.0
        elif ratios.cash_conversion_cycle <= 90:
            working_capital_score = 50.0
        else:
            working_capital_score = 25.0

        # ----------------------------
        # Capital Allocation
        # ----------------------------
        capital_allocation = self._score(
            ratios.roic,
            excellent=0.20,
            good=0.12,
        )

        # ----------------------------
        # Overall Score
        # ----------------------------
        overall = (
            revenue_quality
            + margin_quality
            + cashflow_quality
            + leverage_score
            + working_capital_score
            + capital_allocation
        ) / 6

        return QualityMetrics(
            revenue_quality_score=revenue_quality,
            margin_stability_score=margin_quality,
            cashflow_quality_score=cashflow_quality,
            leverage_score=leverage_score,
            working_capital_score=working_capital_score,
            capital_allocation_score=capital_allocation,
            overall_quality_score=overall,
        )