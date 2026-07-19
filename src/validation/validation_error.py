"""
Project Titan

Validation Error
"""

from dataclasses import dataclass


@dataclass(slots=True)
class ValidationError:

    category: str

    field: str

    message: str

    severity: str = "ERROR"