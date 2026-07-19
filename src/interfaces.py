"""
============================================================
PROJECT TITAN
Financial Data Provider Interface
============================================================
"""

from abc import ABC, abstractmethod
import pandas as pd


class FinancialDataProvider(ABC):

    @abstractmethod
    def get_company_profile(self, ticker: str) -> dict:
        """Return company profile"""
        pass

    @abstractmethod
    def get_income_statement(self, ticker: str) -> pd.DataFrame:
        """Return Income Statement"""
        pass

    @abstractmethod
    def get_balance_sheet(self, ticker: str) -> pd.DataFrame:
        """Return Balance Sheet"""
        pass

    @abstractmethod
    def get_cash_flow(self, ticker: str) -> pd.DataFrame:
        """Return Cash Flow Statement"""
        pass

    @abstractmethod
    def get_market_data(self, ticker: str) -> dict:
        """Return Market Data"""
        pass