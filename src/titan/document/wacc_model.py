"""
===========================================================
Project Titan - WACC Models
===========================================================

Models used by the WACC Engine.

===========================================================
"""

from dataclasses import dataclass

from titan.core.types import Percentage

# ==========================================================
# WACC Model
# ==========================================================

@dataclass(frozen=True, slots=True)
class WACCModel:
    """
    Weighted Average Cost of Capital (WACC).
    """


# ==========================================================
# WACC Inputs
# ==========================================================

@dataclass(frozen=True, slots=True)
class WACCInputs:
    """
    Market assumptions required to calculate WACC.
    """

    risk_free_rate: Percentage

    beta: float

    equity_risk_premium: Percentage

    pre_tax_cost_of_debt: Percentage