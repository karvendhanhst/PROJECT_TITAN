"""
============================================================
PROJECT TITAN
Module : Statement Builder
Version : 1.0
Author : Karvendhan G
============================================================

Builds FinancialStatements from raw provider data.

Responsibilities
----------------
- No financial calculations
- No business logic
- No forecasting
- No valuation

Only transforms raw provider data into Project Titan models.
"""

from __future__ import annotations

from typing import Any

import pandas as pd

from src.data.yahoo_mappings import (
    BALANCE_MAPPING,
    CASHFLOW_MAPPING,
    INCOME_MAPPING,
)
from src.titan.models.financial_statements import (
    BalanceSheet,
    CashFlowStatement,
    CompanyProfile,
    FinancialStatements,
    HistoricalPrices,
    IncomeStatement,
    MarketData,
)


class StatementBuilder:

    def build(self, raw_data: dict[str, Any]) -> FinancialStatements:
        """
        Build FinancialStatements from fetch_all() output.
        """

        return FinancialStatements(
            profile=self._build_profile(raw_data["profile"]),
            market=self._build_market(raw_data["market"]),
            income=self._build_income(raw_data["income"]),
            balance=self._build_balance(raw_data["balance"]),
            cashflow=self._build_cashflow(raw_data["cashflow"]),
            prices=self._build_prices(raw_data["prices"]),
        )

    # ======================================================
    # Profile
    # ======================================================

    def _build_profile(self, profile: dict[str, Any]) -> CompanyProfile:

        return CompanyProfile(
            name=profile.get("name", ""),
            ticker=profile.get("ticker", ""),
            sector=profile.get("sector", ""),
            industry=profile.get("industry", ""),
            country=profile.get("country", ""),
            currency=profile.get("currency", ""),
            exchange=profile.get("exchange", ""),
        )

    # ======================================================
    # Market
    # ======================================================

    def _build_market(self, market: dict[str, Any]) -> MarketData:

        return MarketData(
            current_price=market.get("current_price", 0.0),
            market_cap=market.get("market_cap", 0.0),
            enterprise_value=market.get("enterprise_value", 0.0),
            shares_outstanding=market.get("shares_outstanding", 0.0),
            beta=market.get("beta", 0.0),
            week_52_high=market.get("week_52_high", 0.0),
            week_52_low=market.get("week_52_low", 0.0),
        )

    # ======================================================
    # Income Statement
    # ======================================================

    def _build_income(self, df: pd.DataFrame) -> IncomeStatement:

        income = IncomeStatement()

        if df.empty:
            return income

        income.years = [d.year for d in df.columns]

        self._populate_statement(df, income, INCOME_MAPPING)

        return income

    # ======================================================
    # Balance Sheet
    # ======================================================

    def _build_balance(self, df: pd.DataFrame) -> BalanceSheet:

        balance = BalanceSheet()

        if df.empty:
            return balance

        balance.years = [d.year for d in df.columns]

        self._populate_statement(df, balance, BALANCE_MAPPING)

        return balance

    # ======================================================
    # Cash Flow
    # ======================================================

    def _build_cashflow(self, df: pd.DataFrame) -> CashFlowStatement:

        cashflow = CashFlowStatement()

        if df.empty:
            return cashflow

        cashflow.years = [d.year for d in df.columns]

        self._populate_statement(df, cashflow, CASHFLOW_MAPPING)

        return cashflow

    # ======================================================
    # Historical Prices
    # ======================================================

    def _build_prices(self, df: pd.DataFrame) -> HistoricalPrices:

        prices = HistoricalPrices()

        if df.empty:
            return prices

        prices.dates = [str(d.date()) for d in df.index]

        prices.open = df["Open"].fillna(0).tolist()
        prices.high = df["High"].fillna(0).tolist()
        prices.low = df["Low"].fillna(0).tolist()
        prices.close = df["Close"].fillna(0).tolist()
        prices.volume = df["Volume"].fillna(0).astype(int).tolist()

        return prices

    # ======================================================
    # Generic Mapper
    # ======================================================

    def _populate_statement(
        self,
        dataframe: pd.DataFrame,
        model: Any,
        mapping: dict[str, str],
    ) -> None:
        """
        Generic mapper from DataFrame rows to dataclass attributes.
        """

        for yahoo_name, titan_name in mapping.items():

            if yahoo_name not in dataframe.index:
                continue

            values = dataframe.loc[yahoo_name]

            if isinstance(values, pd.Series):
                setattr(
                    model,
                    titan_name,
                    values.fillna(0).tolist(),
                )