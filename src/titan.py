"""
===========================================================
Project Titan - Master Engine
===========================================================

Single entry point for the complete valuation platform.

Author : Project Titan
===========================================================
"""

from src1.extraction.yahoo_fetcher import YahooFetcher
from src1.mapper.financial_mapper import FinancialMapper

from src1.processor.historical_processor import HistoricalProcessor

from src1.forecast.forecast_engine import ForecastEngine

from src1.valuation.dcf_engine import DCFEngine
from src1.valuation.sensitivity_engine import SensitivityEngine
from src1.valuation.relative_valuation import RelativeValuationEngine
from src1.valuation.football_field import FootballFieldEngine


class Titan:

    def __init__(self):

        self.fetcher = YahooFetcher()

        self.mapper = FinancialMapper()

        self.historical = HistoricalProcessor()

        self.forecast = ForecastEngine()

        self.dcf = DCFEngine()

        self.sensitivity = SensitivityEngine()

        self.relative = RelativeValuationEngine()

        self.football = FootballFieldEngine()

    def analyze(self, ticker: str):

        print("=" * 60)
        print("PROJECT TITAN")
        print("=" * 60)

        print(f"Analyzing : {ticker}")

        print()

        print("Step 1 : Download Financial Statements")

        financials = self.fetcher.fetch(ticker)

        print("✓ Completed")

        print()

        print("Step 2 : Mapping Financial Statements")

        mapped = self.mapper.map(financials)

        print("✓ Completed")

        print()

        print("Step 3 : Historical Analysis")

        historical = self.historical.run(mapped)

        print("✓ Completed")

        print()

        print("Step 4 : Forecast")

        forecast = self.forecast.run(historical)

        print("✓ Completed")

        print()

        print("Step 5 : DCF")

        dcf = self.dcf.run(forecast)

        print("✓ Completed")

        print()

        return {

            "historical": historical,

            "forecast": forecast,

            "valuation": dcf

        }