"""
===========================================================
Project Titan - WACC Engine
===========================================================

Calculates the Weighted Average Cost of Capital (WACC)
using the Capital Asset Pricing Model (CAPM).

Formula:

    Cost of Equity
        = Risk Free Rate
        + Beta × Equity Risk Premium

    After Tax Cost of Debt
        = Pre Tax Cost of Debt × (1 − Tax Rate)

    WACC
        = Equity Weight × Cost of Equity
        + Debt Weight × After Tax Cost of Debt
===========================================================
"""

from dataclasses import dataclass

from titan.core.exceptions import ValidationError
from titan.core.types import Percentage
from src.titan.models.forecast_model import ForecastModel
from src.titan.models.wacc_inputs import WACCInputs
from src.titan.models.valuation_model import WACCModel
from titan.valuation.base_engine import ValuationEngine


# ==========================================================
# Request Model
# ==========================================================

@dataclass(frozen=True, slots=True)
class WACCRequest:
    """
    Request object supplied to the WACC engine.
    """

    forecast: ForecastModel
    inputs: WACCInputs


# ==========================================================
# WACC Engine
# ==========================================================

class WACCEngine(
    ValuationEngine[WACCRequest, WACCModel]
):
    """
    Calculates the Weighted Average Cost of Capital.
    """

    def calculate(
        self,
        data: WACCRequest,
    ) -> WACCModel:
        """
        Calculate WACC.
        """

        self._validate(data)

        tax_rate = data.forecast.assumptions.tax_rate

        cost_of_equity = self._calculate_cost_of_equity(
            data.inputs.risk_free_rate,
            data.inputs.beta,
            data.inputs.equity_risk_premium,
        )

        after_tax_cost_of_debt = (
            self._calculate_after_tax_cost_of_debt(
                data.inputs.pre_tax_cost_of_debt,
                tax_rate,
            )
        )

        equity_weight, debt_weight = (
            self._calculate_capital_weights(
                data.inputs.market_value_of_equity,
                data.inputs.market_value_of_debt,
            )
        )

        return self._build_model(
            data=data,
            tax_rate=tax_rate,
            cost_of_equity=cost_of_equity,
            after_tax_cost_of_debt=after_tax_cost_of_debt,
            equity_weight=equity_weight,
            debt_weight=debt_weight,
        )

    # ------------------------------------------------------
    # Validation
    # ------------------------------------------------------

    def _validate(
        self,
        data: WACCRequest,
    ) -> None:

        if data is None:
            raise ValidationError(
                "WACC request cannot be None."
            )

        if data.forecast is None:
            raise ValidationError(
                "Forecast model cannot be None."
            )

        if data.inputs is None:
            raise ValidationError(
                "WACC inputs cannot be None."
            )

        if not (
            0.0 <= data.forecast.assumptions.tax_rate <= 1.0
        ):
            raise ValidationError(
                "Tax rate must be between 0 and 1."
            )

        if data.inputs.beta < 0:
            raise ValidationError(
                "Beta cannot be negative."
            )

        if data.inputs.market_value_of_equity <= 0:
            raise ValidationError(
                "Market value of equity must be positive."
            )

        if data.inputs.market_value_of_debt < 0:
            raise ValidationError(
                "Market value of debt cannot be negative."
            )

    # ------------------------------------------------------
    # Cost of Equity
    # ------------------------------------------------------

    def _calculate_cost_of_equity(
        self,
        risk_free_rate: Percentage,
        beta: float,
        equity_risk_premium: Percentage,
    ) -> Percentage:
        """
        CAPM

        Re = Rf + Beta × ERP
        """

        return (
            risk_free_rate
            + beta * equity_risk_premium
        )

    # ------------------------------------------------------
    # Cost of Debt
    # ------------------------------------------------------

    def _calculate_after_tax_cost_of_debt(
        self,
        pre_tax_cost_of_debt: Percentage,
        tax_rate: Percentage,
    ) -> Percentage:
        """
        After-tax cost of debt.

        Rd × (1 − Tax)
        """

        return pre_tax_cost_of_debt * (
            1.0 - tax_rate
        )

    # ------------------------------------------------------
    # Capital Structure
    # ------------------------------------------------------

    def _calculate_capital_weights(
        self,
        market_value_of_equity: float,
        market_value_of_debt: float,
    ) -> tuple[Percentage, Percentage]:
        """
        Calculate capital structure weights.
        """

        total_capital = (
            market_value_of_equity
            + market_value_of_debt
        )

        if total_capital <= 0:
            raise ValidationError(
                "Total capital must be greater than zero."
            )

        equity_weight = (
            market_value_of_equity
            / total_capital
        )

        debt_weight = (
            market_value_of_debt
            / total_capital
        )

        return equity_weight, debt_weight
        # ------------------------------------------------------
    # WACC
    # ------------------------------------------------------

    def _calculate_wacc(
        self,
        equity_weight: Percentage,
        debt_weight: Percentage,
        cost_of_equity: Percentage,
        after_tax_cost_of_debt: Percentage,
    ) -> Percentage:
        """
        Calculate Weighted Average Cost of Capital.

        Formula:

            WACC =
                Equity Weight × Cost of Equity
                +
                Debt Weight × After-Tax Cost of Debt
        """

        return (
            equity_weight * cost_of_equity
            + debt_weight * after_tax_cost_of_debt
        )

    # ------------------------------------------------------
    # Model Builder
    # ------------------------------------------------------

    def _build_model(
        self,
        data: WACCRequest,
        tax_rate: Percentage,
        cost_of_equity: Percentage,
        after_tax_cost_of_debt: Percentage,
        equity_weight: Percentage,
        debt_weight: Percentage,
    ) -> WACCModel:
        """
        Build immutable WACCModel.
        """

        wacc = self._calculate_wacc(
            equity_weight=equity_weight,
            debt_weight=debt_weight,
            cost_of_equity=cost_of_equity,
            after_tax_cost_of_debt=after_tax_cost_of_debt,
        )

        return WACCModel(
            # -------------------------
            # Market Inputs
            # -------------------------
            risk_free_rate=data.inputs.risk_free_rate,
            beta=data.inputs.beta,
            equity_risk_premium=data.inputs.equity_risk_premium,
            tax_rate=tax_rate,

            # -------------------------
            # Cost of Capital
            # -------------------------
            cost_of_equity=cost_of_equity,
            pre_tax_cost_of_debt=data.inputs.pre_tax_cost_of_debt,
            after_tax_cost_of_debt=after_tax_cost_of_debt,

            # -------------------------
            # Capital Structure
            # -------------------------
            equity_weight=equity_weight,
            debt_weight=debt_weight,

            # -------------------------
            # Final Result
            # -------------------------
            wacc=wacc,
        )