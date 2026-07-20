"""
Terminal Value Models

Defines request and response models for terminal value calculations.

Supported Methods
-----------------
1. Gordon Growth Method
2. Exit Multiple Method
"""

from __future__ import annotations

from abc import ABC
from dataclasses import dataclass
from enum import Enum


class TerminalValueMethod(str, Enum):
    """
    Supported terminal valuation methodologies.
    """

    GORDON_GROWTH = "Gordon Growth"
    EXIT_MULTIPLE = "Exit Multiple"


class CalculationBasis(str, Enum):
    """
    Financial metric used as the basis
    for terminal value calculation.
    """

    FCFF = "FCFF"
    EBITDA = "EBITDA"


# ==========================================================
# Request Models
# ==========================================================


@dataclass(frozen=True, slots=True)
class TerminalValueRequest(ABC):
    """
    Base class for all terminal value requests.
    """


@dataclass(frozen=True, slots=True)
class GordonGrowthRequest(TerminalValueRequest):
    """
    Request model for Gordon Growth Method.
    """

    final_year_fcff: float
    discount_rate: float
    terminal_growth_rate: float


@dataclass(frozen=True, slots=True)
class ExitMultipleRequest(TerminalValueRequest):
    """
    Request model for Exit Multiple Method.
    """

    final_year_ebitda: float
    exit_multiple: float


# ==========================================================
# Result Model
# ==========================================================


@dataclass(frozen=True, slots=True)
class TerminalValueResult:
    """
    Terminal value calculation result.
    """

    method: TerminalValueMethod

    calculation_basis: CalculationBasis

    terminal_value: float

    assumption: float