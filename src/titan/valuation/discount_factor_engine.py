"""
===========================================================
Project Titan - Discount Factor Engine
===========================================================

Author  : Project Titan

Purpose :
Calculates discount factors used throughout the valuation
framework.

Supports:

- Standard End-of-Year Convention
- Mid-Year Convention

Formula:

Standard:

    DF = 1 / (1 + r)^n

Mid-Year:

    DF = 1 / (1 + r)^(n - 0.5)

===========================================================
"""

from titan.core.exceptions import ValidationError
from src.models.discount_factor_model import (
    DiscountFactor,
    DiscountFactorRequest,
)
from titan.valuation.base_engine import ValuationEngine


class DiscountFactorEngine(
    ValuationEngine[
        DiscountFactorRequest,
        list[DiscountFactor],
    ]
):
    """
    Generates discount factors for each forecast year.
    """

    def calculate(
        self,
        data: DiscountFactorRequest,
    ) -> list[DiscountFactor]:
        """
        Calculate discount factors.
        """

        self._validate(data)

        factors: list[DiscountFactor] = []

        for year in range(1, data.forecast_years + 1):

            factor = self._build_factor(
                year=year,
                discount_rate=data.discount_rate,
                use_mid_year=data.use_mid_year_convention,
            )

            factors.append(factor)

        return factors

    # ------------------------------------------------------
    # Validation
    # ------------------------------------------------------

    def _validate(
        self,
        data: DiscountFactorRequest,
    ) -> None:
        """
        Validate request.
        """

        if data is None:
            raise ValidationError(
                "Discount factor request cannot be None."
            )

        if data.forecast_years <= 0:
            raise ValidationError(
                "Forecast years must be greater than zero."
            )

        if data.discount_rate < 0:
            raise ValidationError(
                "Discount rate cannot be negative."
            )

    # ------------------------------------------------------
    # Calculation
    # ------------------------------------------------------

    def _calculate_discount_factor(
        self,
        year: int,
        discount_rate: float,
        use_mid_year: bool,
    ) -> float:
        """
        Calculate a single discount factor.
        """

        exponent = (
            year - 0.5
            if use_mid_year
            else year
        )

        return 1.0 / (
            (1.0 + discount_rate) ** exponent
        )

    # ------------------------------------------------------
    # Builder
    # ------------------------------------------------------

    def _build_factor(
        self,
        year: int,
        discount_rate: float,
        use_mid_year: bool,
    ) -> DiscountFactor:
        """
        Build DiscountFactor model.
        """

        return DiscountFactor(
            year=year,
            discount_rate=discount_rate,
            discount_factor=self._calculate_discount_factor(
                year=year,
                discount_rate=discount_rate,
                use_mid_year=use_mid_year,
            ),
        )