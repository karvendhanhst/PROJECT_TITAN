from enum import Enum


class DiscountConvention(str, Enum):
    """Discounting convention."""

    END_YEAR = "end_year"
    MID_YEAR = "mid_year"


class TerminalValueMethod(str, Enum):
    """Terminal value methodology."""

    GORDON_GROWTH = "gordon_growth"
    EXIT_MULTIPLE = "exit_multiple"


class ForecastMethod(str, Enum):
    """Forecast methodology."""

    MANUAL = "manual"
    HISTORICAL = "historical"
    REGRESSION = "regression"