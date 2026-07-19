"""
===========================================================
Project Titan

Analysis Service

Main orchestration service for the complete analysis
pipeline.

Author : Project Titan
Version : 1.0.0
===========================================================
"""

from __future__ import annotations

from typing import Any

from src.titan.models.analysis_result import AnalysisResult


class AnalysisService:
    """
    Main orchestration service.

    Coordinates the complete financial analysis workflow.
    """

    def __init__(
        self,
        fetcher: Any,
        mapper: Any,
        historical_engine: Any,
        forecast_engine: Any,
        dcf_engine: Any,
        relative_engine: Any = None,
        sensitivity_engine: Any = None,
        football_engine: Any = None,
        report_generator: Any = None,
    ) -> None:

        self.fetcher = fetcher
        self.mapper = mapper
        self.historical_engine = historical_engine
        self.forecast_engine = forecast_engine
        self.dcf_engine = dcf_engine

        self.relative_engine = relative_engine
        self.sensitivity_engine = sensitivity_engine
        self.football_engine = football_engine
        self.report_generator = report_generator

    # =====================================================
    # Complete Analysis Pipeline
    # =====================================================

    def analyze(self, ticker: str) -> AnalysisResult:
        """
        Run the complete Project Titan pipeline.
        """

        print("=" * 60)
        print("PROJECT TITAN")
        print("=" * 60)
        print(f"Analyzing : {ticker}")
        print()

        # -------------------------------------------------
        # Data Fetch
        # -------------------------------------------------

        print("Step 1 : Download Financial Statements")

        financial_data = self.fetcher.fetch(ticker)

        print("✓ Completed")
        print()

        # -------------------------------------------------
        # Mapping
        # -------------------------------------------------

        print("Step 2 : Mapping Statements")

        mapped_data = self.mapper.map(financial_data)

        print("✓ Completed")
        print()

        # -------------------------------------------------
        # Historical Analysis
        # -------------------------------------------------

        print("Step 3 : Historical Analysis")

        historical = self.historical_engine.run(mapped_data)

        print("✓ Completed")
        print()

        # -------------------------------------------------
        # Forecast
        # -------------------------------------------------

        print("Step 4 : Forecast")

        forecast = self.forecast_engine.run(historical)

        print("✓ Completed")
        print()

        # -------------------------------------------------
        # DCF
        # -------------------------------------------------

        print("Step 5 : DCF Valuation")

        valuation = self.dcf_engine.run(forecast)

        print("✓ Completed")
        print()

        # -------------------------------------------------
        # Relative Valuation
        # -------------------------------------------------

        relative = None

        if self.relative_engine:

            print("Step 6 : Relative Valuation")

            relative = self.relative_engine.run()

            print("✓ Completed")
            print()

        # -------------------------------------------------
        # Sensitivity
        # -------------------------------------------------

        sensitivity = None

        if self.sensitivity_engine:

            print("Step 7 : Sensitivity")

            sensitivity = self.sensitivity_engine.run()

            print("✓ Completed")
            print()

        # -------------------------------------------------
        # Football Field
        # -------------------------------------------------

        football = None

        if self.football_engine:

            print("Step 8 : Football Field")

            football = self.football_engine.run()

            print("✓ Completed")
            print()

        # -------------------------------------------------
        # Report
        # -------------------------------------------------

        report = None

        if self.report_generator:

            print("Step 9 : Report")

            report = self.report_generator.generate()

            print("✓ Completed")
            print()

        # -------------------------------------------------
        # Result
        # -------------------------------------------------

        result = AnalysisResult(
            company_name=ticker,
            ticker=ticker,
            historical=historical,
            forecast=forecast,
            valuation=valuation,
            relative=relative,
            sensitivity=sensitivity,
            football_field=football,
            report=report,
        )

        result.add_metadata(
            "pipeline",
            "Project Titan v1.1"
        )

        return result