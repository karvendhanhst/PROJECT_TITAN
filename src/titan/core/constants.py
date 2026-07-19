"""
===========================================================
Project Titan - Constants
===========================================================

Purpose
-------
Defines project-wide immutable constants.

These constants are shared across the Titan framework and
should never contain business logic.
===========================================================
"""

from __future__ import annotations

# ==========================================================
# Application
# ==========================================================

APP_NAME = "Project Titan"

VERSION = "1.0.0"

# ==========================================================
# Financial Defaults
# ==========================================================

DEFAULT_FORECAST_YEARS = 10

DEFAULT_TERMINAL_GROWTH_RATE = 0.03

DEFAULT_TAX_RATE = 0.25

# ==========================================================
# Numerical Constants
# ==========================================================

PERCENTAGE_SCALE = 100.0

BASIS_POINTS_SCALE = 10_000.0

EPSILON = 1e-9

# ==========================================================
# Report Formatting
# ==========================================================

DEFAULT_DECIMAL_PLACES = 2

PERCENTAGE_DECIMAL_PLACES = 2

CURRENCY_DECIMAL_PLACES = 2

# ==========================================================
# Validation Limits
# ==========================================================

MIN_FORECAST_YEARS = 1

MAX_FORECAST_YEARS = 30