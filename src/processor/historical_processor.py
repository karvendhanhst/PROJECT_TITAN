"""
===========================================================
Project Titan - Historical Processor
===========================================================

Orchestrates the complete historical analysis.

Author : Project Titan
===========================================================
"""

from src1.processor.growth_engine import GrowthEngine
from src1.processor.ratio_engine import RatioEngine
from src1.processor.quality_engine import QualityEngine
from src1.processor.assumption_builder import AssumptionBuilder

from src1.models.historical_model import HistoricalAnalysis


class HistoricalProcessor:

    def __init__(self):

        self.growth_engine = GrowthEngine()
        self.ratio_engine = RatioEngine()
        self.quality_engine = QualityEngine()
        self.assumption_builder = AssumptionBuilder()

    def run(
        self,
        growth_inputs: dict,
        ratio_inputs: dict,
    ) -> HistoricalAnalysis:
        """
        Run complete historical analysis.

        Parameters
        ----------
        growth_inputs : dict
            Inputs required by GrowthEngine

        ratio_inputs : dict
            Inputs required by RatioEngine
        """

        growth = self.growth_engine.run(**growth_inputs)

        ratios = self.ratio_engine.run(**ratio_inputs)

        quality = self.quality_engine.run(
            growth,
            ratios,
        )

        assumptions = self.assumption_builder.run(
            growth,
            ratios,
            quality,
        )

        return HistoricalAnalysis(
            growth=growth,
            ratios=ratios,
            quality=quality,
            assumptions=assumptions,
        )