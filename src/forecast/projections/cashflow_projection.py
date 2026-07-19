"""
===========================================================
Project Titan - Cash Flow Projection
===========================================================

Author  : Project Titan

Purpose :
Projects Free Cash Flow to Firm (FCFF).

Formula

EBIT
- Tax
= NOPAT

NOPAT
+ Depreciation
- CapEx
- Change in Net Working Capital

= FCFF

===========================================================
"""

from src.titan.models.projection_inputs import ProjectionInputs
from src.titan.models.forecast_model import ForecastModel


class CashFlowProjection:
    """
    Projects Free Cash Flow to Firm (FCFF).
    """

    def run(
        self,
        inputs: ProjectionInputs,
        forecast: ForecastModel,
    ) -> ForecastModel:

        ebit = forecast.income.ebit

        depreciation = forecast.cashflow.depreciation

        capex = forecast.cashflow.capex

        tax = forecast.income.tax_expense

        receivables = forecast.balance.receivables

        inventory = forecast.balance.inventory

        payables = forecast.balance.payables

        operating_cf = []

        free_cash_flow = []

        previous_nwc = self._current_nwc(inputs)

        for i in range(len(ebit)):

            nopat = ebit[i] - tax[i]

            nwc = (
                receivables[i]
                + inventory[i]
                - payables[i]
            )

            delta_nwc = nwc - previous_nwc

            ocf = nopat + depreciation[i]

            fcff = (
                ocf
                - capex[i]
                - delta_nwc
            )

            operating_cf.append(ocf)

            free_cash_flow.append(fcff)

            previous_nwc = nwc

        forecast.cashflow.operating_cash_flow = operating_cf

        forecast.cashflow.free_cash_flow = free_cash_flow

        return forecast

    # --------------------------------------------------

    def _current_nwc(
        self,
        inputs: ProjectionInputs,
    ) -> float:
        """
        Latest historical Net Working Capital.
        """

        balance = inputs.financials.balance_sheet

        receivables = balance.receivables[-1]

        inventory = balance.inventory[-1]

        payables = balance.payables[-1]

        return (
            receivables
            + inventory
            - payables
        )