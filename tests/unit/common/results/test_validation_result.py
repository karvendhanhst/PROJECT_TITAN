from titan.common.results.validation_result import ValidationResult
from titan.common.results.validation import (
    ValidationIssue,
    ValidationSeverity,
)

def test_valid_result():
    result = ValidationResult()

    assert result.is_valid


def test_error_result():
    issue = ValidationIssue(
        code="001",
        message="Error",
        severity=ValidationSeverity.ERROR,
    )

    result = ValidationResult(
        issues=(issue,),
    )

    assert result.has_errors
    assert not result.is_valid