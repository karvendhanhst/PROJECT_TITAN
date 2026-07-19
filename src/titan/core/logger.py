"""
===========================================================
Project Titan - Logging
===========================================================

Purpose
-------
Centralized logging configuration for Project Titan.

All modules should obtain loggers using `get_logger()`
instead of creating their own.

Responsibilities
----------------
- Configure application logging
- Provide consistent formatting
- Prevent duplicate handlers
===========================================================
"""

from __future__ import annotations

import logging
from typing import Final

# ==========================================================
# Constants
# ==========================================================

_LOG_FORMAT: Final[str] = (
    "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
)

_DATE_FORMAT: Final[str] = "%Y-%m-%d %H:%M:%S"

_DEFAULT_LEVEL: Final[int] = logging.INFO


# ==========================================================
# Logger Factory
# ==========================================================

def get_logger(name: str) -> logging.Logger:
    """
    Return a configured logger.

    Parameters
    ----------
    name:
        Logger name (normally __name__).

    Returns
    -------
    logging.Logger
        Configured logger instance.
    """

    logger = logging.getLogger(name)

    if logger.handlers:
        return logger

    logger.setLevel(_DEFAULT_LEVEL)

    handler = logging.StreamHandler()

    formatter = logging.Formatter(
        fmt=_LOG_FORMAT,
        datefmt=_DATE_FORMAT,
    )

    handler.setFormatter(formatter)

    logger.addHandler(handler)

    logger.propagate = False

    return logger