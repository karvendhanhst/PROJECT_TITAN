"""
============================================================
PROJECT TITAN
Module : Data Fetcher
Version : 2.0
Author : Karvendhan G
============================================================
"""

from typing import Any, Dict

import pandas as pd
import yfinance as yf


class DataFetcher:
    """
    Fetches financial data from Yahoo Finance.

    This class ONLY fetches raw data.
    It does not perform calculations or business logic.
    """

    def __init__(self, ticker: str):

        self.ticker = ticker.upper()

        if not self.ticker.endswith(".NS"):
            self.yahoo_symbol = f"{self.ticker}.NS"
        else:
            self.yahoo_symbol = self.ticker

        self.stock = yf.Ticker(self.yahoo_symbol)

        self._info = None

    # ==========================================================
    # Internal
    # ==========================================================

    @property
    def info(self) -> Dict[str, Any]:
        """
        Lazily cache stock.info.
        """

        if self._info is None:
            self._info = self.stock.info

        return self._info

    # ==========================================================
    # Company Profile
    # ==========================================================

    def company_profile(self) -> Dict[str, Any]:

        info = self.info

        return {
            "name": info.get("longName"),
            "ticker": self.ticker,
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "country": info.get("country"),
            "currency": info.get("currency"),
            "exchange": info.get("exchange"),
        }

    # ==========================================================
    # Market Data
    # ==========================================================

    def market_data(self) -> Dict[str, Any]:

        info = self.info

        return {
            "current_price": info.get("currentPrice"),
            "market_cap": info.get("marketCap"),
            "enterprise_value": info.get("enterpriseValue"),
            "shares_outstanding": info.get("sharesOutstanding"),
            "beta": info.get("beta"),
            "week_52_high": info.get("fiftyTwoWeekHigh"),
            "week_52_low": info.get("fiftyTwoWeekLow"),
        }

    # ==========================================================
    # Income Statement
    # ==========================================================

    def income_statement(self) -> pd.DataFrame:
        """
        Returns annual income statement.
        """

        return self.stock.financials.copy()

    # ==========================================================
    # Balance Sheet
    # ==========================================================

    def balance_sheet(self) -> pd.DataFrame:
        """
        Returns annual balance sheet.
        """

        return self.stock.balance_sheet.copy()

    # ==========================================================
    # Cash Flow Statement
    # ==========================================================

    def cashflow_statement(self) -> pd.DataFrame:
        """
        Returns annual cash flow statement.
        """

        return self.stock.cashflow.copy()

    # ==========================================================
    # Historical Prices
    # ==========================================================

    def historical_price(
        self,
        period: str = "5y",
        interval: str = "1d",
    ) -> pd.DataFrame:
        """
        Returns historical OHLCV prices.
        """

        return self.stock.history(
            period=period,
            interval=interval,
            auto_adjust=False,
        )

    # ==========================================================
    # Dividend History
    # ==========================================================

    def dividends(self) -> pd.Series:

        return self.stock.dividends.copy()

    # ==========================================================
    # Stock Splits
    # ==========================================================

    def stock_splits(self) -> pd.Series:

        return self.stock.splits.copy()

    # ==========================================================
    # Actions
    # ==========================================================

    def actions(self) -> pd.DataFrame:

        return self.stock.actions.copy()

    # ==========================================================
    # Complete Raw Dataset
    # ==========================================================

    def fetch_all(self) -> Dict[str, Any]:
        """
        Fetches every raw dataset required by Project Titan.

        Returns
        -------
        dict
            Raw provider data.
        """

        return {
            "profile": self.company_profile(),
            "market": self.market_data(),
            "income": self.income_statement(),
            "balance": self.balance_sheet(),
            "cashflow": self.cashflow_statement(),
            "prices": self.historical_price(),
            "dividends": self.dividends(),
            "splits": self.stock_splits(),
            "actions": self.actions(),
        }

    # ==========================================================
    # Connection Test
    # ==========================================================

    def test_connection(self) -> bool:

        try:

            return bool(self.info)

        except Exception:

            return False