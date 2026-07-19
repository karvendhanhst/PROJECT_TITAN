"""
Yahoo Finance Fetcher
"""

import yfinance as yf

from .data_source import DataSource


class YahooFetcher(DataSource):

    def __init__(self):
        self.company = None

    def _load(self, ticker):

        if self.company is None or self.company.ticker != ticker:
            self.company = yf.Ticker(ticker)

    def fetch_income_statement(self, ticker):

        self._load(ticker)

        return self.company.financials

    def fetch_balance_sheet(self, ticker):

        self._load(ticker)

        return self.company.balance_sheet

    def fetch_cashflow(self, ticker):

        self._load(ticker)

        return self.company.cashflow

    def fetch_company_profile(self, ticker):

        self._load(ticker)

        return self.company.info