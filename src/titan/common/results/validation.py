"""
Validation models.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class ValidationSeverity(str, Enum):
    """
    Severity of a validation finding.
    """

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    """
    Represents a single validation finding.
    """

    code: str
    message: str
    severity: ValidationSeverity
    location: str | None = None