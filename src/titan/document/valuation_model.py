"""
===========================================================
Project Titan - Valuation Models
===========================================================

Author  : Project Titan

Purpose :
Domain models used throughout the valuation layer.

These immutable dataclasses represent the outputs of each
stage in the valuation pipeline and are shared across:

- FCFF Engine
- WACC Engine
- Discount Factor Engine
- Terminal Value Engine
- Valuation Processor
- Reverse DCF
- Sensitivity Analysis
- Monte Carlo Simulation

===========================================================
"""

from dataclasses import dataclass, field

from titan.core.enums import Recommendation, TerminalValueMethod
from titan.core.types import (
    DiscountRate,
    Money,
    Multiple,
    Percentage,
    Shares,
    Year,
)


# ==========================================================
# FCFF Projection
# ==========================================================

@dataclass(frozen=True, slots=True)
class FCFFProjection:
    """
    Free Cash Flow to Firm (FCFF) projection for a single year.
    """

    year: Year

    revenue: Money

    ebit: Money

    tax_rate: Percentage

    nopat: Money

    depreciation: Money

    capital_expenditure: Money

    operating_working_capital: Money

    change_in_working_capital: Money

    fcff: Money




    # ----------------------------
    # Market Inputs
    # ----------------------------

    risk_free_rate: Percentage

    beta: float

    equity_risk_premium: Percentage

    tax_rate: Percentage

    # ----------------------------
    # Cost of Capital
    # ----------------------------

    cost_of_equity: Percentage

    pre_tax_cost_of_debt: Percentage

    after_tax_cost_of_debt: Percentage

    # ----------------------------
    # Capital Structure
    # ----------------------------

    equity_weight: Percentage

    debt_weight: Percentage

    # ----------------------------
    # Final Result
    # ----------------------------

    wacc: Percentage


# ==========================================================
# Discounted FCFF
# ==========================================================

@dataclass(frozen=True, slots=True)
class DiscountedFCFF:
    """
    Present value of FCFF.
    """

    year: Year

    fcff: Money

    discount_rate: DiscountRate

    discount_factor: float

    present_value: Money


# ==========================================================
# Terminal Value
# ==========================================================

@dataclass(frozen=True, slots=True)
class TerminalValue:
    """
    Terminal value calculation.
    """

    method: TerminalValueMethod

    terminal_growth_rate: Percentage | None = None

    exit_multiple: Multiple | None = None

    terminal_value: Money = 0.0

    discounted_terminal_value: Money = 0.0


# ==========================================================
# Enterprise Value
# ==========================================================

@dataclass(frozen=True, slots=True)
class EnterpriseValue:
    """
    Enterprise value reconciliation.
    """

    present_value_fcff: Money

    present_value_terminal: Money

    enterprise_value: Money


# ==========================================================
# Equity Value
# ==========================================================

@dataclass(frozen=True, slots=True)
class EquityValue:
    """
    Equity value reconciliation.
    """

    enterprise_value: Money

    cash_and_equivalents: Money

    total_debt: Money

    minority_interest: Money

    preferred_equity: Money

    non_operating_assets: Money

    equity_value: Money


# ==========================================================
# Intrinsic Value
# ==========================================================

@dataclass(frozen=True, slots=True)
class IntrinsicValue:
    """
    Intrinsic value per share.
    """

    equity_value: Money

    diluted_shares_outstanding: Shares

    intrinsic_value_per_share: Money


# ==========================================================
# Margin of Safety
# ==========================================================

@dataclass(frozen=True, slots=True)
class MarginOfSafety:
    """
    Margin of safety analysis.
    """

    intrinsic_value: Money

    market_price: Money

    margin_of_safety: Percentage

    recommendation: Recommendation


# ==========================================================
# Final Valuation Result
# ==========================================================

@dataclass(frozen=True, slots=True)
class ValuationResult:
    """
    Complete valuation result.

    This is the final output of the valuation pipeline.
    """

    fcff_projections: list[FCFFProjection] = field(
        default_factory=list
    )

    wacc: WACCModel | None = None

    discounted_fcff: list[DiscountedFCFF] = field(
        default_factory=list
    )

    terminal_value: TerminalValue | None = None

    enterprise_value: EnterpriseValue | None = None

    equity_value: EquityValue | None = None

    intrinsic_value: IntrinsicValue | None = None

    margin_of_safety: MarginOfSafety | None = None
# ==========================================================
# Discount Factor
# ==========================================================

@dataclass(frozen=True, slots=True)
class DiscountFactor:
    """
    Discount factor for one forecast year.
    """

    year: Year

    discount_rate: DiscountRate

    discount_factor: float


# ==========================================================
# Discount Factor Result
# ==========================================================

@dataclass(frozen=True, slots=True)
class DiscountFactorResult:
    """
    Collection of discount factors.
    """

    factors: list[DiscountFactor] = field(
        default_factory=list
    )
