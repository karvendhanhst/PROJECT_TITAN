"""
Validation result model.
"""

from __future__ import annotations

from dataclasses import dataclass

from titan.common.results.validation import ValidationIssue
from titan.common.results.validation import ValidationSeverity


@dataclass(frozen=True, slots=True)
class ValidationResult:
    """
    Result of validating an object.
    """

    issues: tuple[ValidationIssue, ...] = ()

    @property
    def is_valid(self) -> bool:
        """
        Returns True when no ERROR severity issues exist.
        """

        return not any(
            issue.severity is ValidationSeverity.ERROR
            for issue in self.issues
        )

    @property
    def has_warnings(self) -> bool:
        return any(
            issue.severity is ValidationSeverity.WARNING
            for issue in self.issues
        )

    @property
    def has_errors(self) -> bool:
        return any(
            issue.severity is ValidationSeverity.ERROR
            for issue in self.issues
        )