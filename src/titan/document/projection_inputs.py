"""
===========================================================
Project Titan - Projection Inputs
===========================================================

Author  : Project Titan

Purpose :
Strongly typed input model used by the Projection Pipeline.

This model groups all information required to generate
financial projections while keeping the pipeline interface
clean and extensible.

Shared Between:

- ForecastEngine
- ProjectionPipeline
- RevenueProjection
- MarginProjection
- WorkingCapitalProjection
- CapexProjection
- DepreciationProjection
- CashFlowProjection

===========================================================
"""

from dataclasses import dataclass

from src.titan.models.financial_statements import FinancialStatements
from src.titan.models.historical_model import HistoricalAnalysis


# ==========================================================
# Projection Inputs
# ==========================================================

@dataclass(slots=True)
class ProjectionInputs:
    """
    Container for all inputs required by the projection layer.

    Keeping all projection inputs in a single model avoids
    passing numerous parameters through every projection
    component and allows future extensions without changing
    method signatures.
    """

    financials: FinancialStatements

    historical: HistoricalAnalysis