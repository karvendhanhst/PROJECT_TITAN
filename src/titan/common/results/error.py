"""
Project Titan - Error model.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Error:
    """
    Represents a processing error.
    """

    code: str
    message: str