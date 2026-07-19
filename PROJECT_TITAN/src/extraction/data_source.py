"""
Abstract interface for every financial data provider.
"""

from abc import ABC, abstractmethod


class DataSource(ABC):

    @abstractmethod
    def fetch_income_statement(self, ticker: str):
        pass

    @abstractmethod
    def fetch_balance_sheet(self, ticker: str):
        pass

    @abstractmethod
    def fetch_cashflow(self, ticker: str):
        pass

    @abstractmethod
    def fetch_company_profile(self, ticker: str):
        pass