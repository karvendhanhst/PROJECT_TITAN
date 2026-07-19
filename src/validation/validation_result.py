"""
Project Titan

Validation Result
"""

from dataclasses import dataclass, field

from src1.validation.validation_error import ValidationError


@dataclass(slots=True)
class ValidationResult:

    valid: bool = True

    errors: list[ValidationError] = field(default_factory=list)

    warnings: list[ValidationError] = field(default_factory=list)

    def add_error(self, category, field, message):

        self.valid = False

        self.errors.append(

            ValidationError(

                category=category,

                field=field,

                message=message,

                severity="ERROR"

            )

        )

    def add_warning(self, category, field, message):

        self.warnings.append(

            ValidationError(

                category=category,

                field=field,

                message=message,

                severity="WARNING"

            )

        )