"""
===========================================================
Project Titan - Custom Exceptions
===========================================================

Author  : Project Titan

Purpose :
Defines the custom exception hierarchy used throughout
Project Titan.

Benefits
--------
- Consistent error handling
- Easier debugging
- Better logging
- Clear separation of error domains

===========================================================
"""


# ==========================================================
# Base Exception
# ==========================================================

class TitanError(Exception):
    """
    Base exception for all Titan errors.
    """

    pass


# ==========================================================
# Validation Errors
# ==========================================================

class ValidationError(TitanError):
    """
    Raised when validation fails.
    """

    pass


# ==========================================================
# Data Layer Errors
# ==========================================================

class DataError(TitanError):
    """
    Base exception for data-related errors.
    """

    pass


class DataFetchError(DataError):
    """
    Raised when data cannot be retrieved from a provider.
    """

    pass


class DataParseError(DataError):
    """
    Raised when raw data cannot be parsed.
    """

    pass


class MissingDataError(DataError):
    """
    Raised when required financial data is missing.
    """

    pass


# ==========================================================
# Historical Analysis Errors
# ==========================================================

class HistoricalAnalysisError(TitanError):
    """
    Raised during historical analysis.
    """

    pass


# ==========================================================
# Forecast Errors
# ==========================================================

class ForecastError(TitanError):
    """
    Raised during financial forecasting.
    """

    pass


# ==========================================================
# Valuation Errors
# ==========================================================

class ValuationError(TitanError):
    """
    Raised during valuation calculations.
    """

    pass


class FormulaError(ValuationError):
    """
    Raised when a valuation formula cannot be computed.
    """

    pass


# ==========================================================
# Pipeline Errors
# ==========================================================

class PipelineError(TitanError):
    """
    Raised when a pipeline execution step fails.
    """

    pass


# ==========================================================
# Report Errors
# ==========================================================

class ReportError(TitanError):
    """
    Raised while generating reports.
    """

    pass


# ==========================================================
# Configuration Errors
# ==========================================================

class ConfigurationError(TitanError):
    """
    Raised for invalid project configuration.
    """

    pass