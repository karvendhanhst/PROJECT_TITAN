"""
Project Titan

Module: Company Ratios
"""

from dataclasses import dataclass, field

from src1.models.profitability_ratios import ProfitabilityRatios
from src1.models.liquidity_ratios import LiquidityRatios
from src1.models.leverage_ratios import LeverageRatios
from src1.models.efficiency_ratios import EfficiencyRatios
from src1.models.valuation_ratios import ValuationRatios
from src1.models.quality_scores import QualityScores


@dataclass(slots=True)
class CompanyRatios:

    profitability: ProfitabilityRatios = field(default_factory=ProfitabilityRatios)

    liquidity: LiquidityRatios = field(default_factory=LiquidityRatios)

    leverage: LeverageRatios = field(default_factory=LeverageRatios)

    efficiency: EfficiencyRatios = field(default_factory=EfficiencyRatios)

    valuation: ValuationRatios = field(default_factory=ValuationRatios)

    quality: QualityScores = field(default_factory=QualityScores)