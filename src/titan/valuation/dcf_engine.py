"""
===========================================================
Project Titan - DCF Engine
===========================================================
"""

from src.titan.models.forecast_model import ForecastModel
from src.titan.models.valuation_model import ValuationResult

from src.utils.finance_utils import (
    discount_cash_flows,
    present_value,
    terminal_value,
    enterprise_value,
    equity_value,
    intrinsic_value_per_share,
)


class DCFEngine:

    def run(
        self,
        forecast: ForecastModel,
    ) -> ValuationResult:

        assumptions = forecast.assumptions

        fcff = forecast.cashflow.free_cash_flow

        wacc = assumptions.wacc

        terminal_growth = assumptions.terminal_growth_rate

        discounted = discount_cash_flows(
            fcff,
            wacc,
        )

        tv = terminal_value(
            fcff[-1],
            wacc,
            terminal_growth,
        )

        discounted_tv = present_value(
            tv,
            wacc,
            len(fcff),
        )

        ev = enterprise_value(
            discounted,
            discounted_tv,
        )

        cash = forecast.balance.cash[-1]

        debt = forecast.balance.debt[-1]

        equity = equity_value(
            ev,
            cash,
            debt,
        )

        shares = (
            forecast.balance
            .shares_outstanding[-1]
        )

        intrinsic = intrinsic_value_per_share(
            equity,
            shares,
        )

        return ValuationResult(
            enterprise_value=ev,
            equity_value=equity,
            intrinsic_value=intrinsic,
            terminal_value=tv,
            discounted_terminal_value=discounted_tv,
            wacc=wacc,
            terminal_growth=terminal_growth,
            discounted_fcff=discounted,
        )