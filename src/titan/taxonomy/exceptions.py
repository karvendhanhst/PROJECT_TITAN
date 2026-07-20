"""
Exceptions raised by the taxonomy package.
"""


class TaxonomyError(Exception):
    """Base exception for taxonomy errors."""


class TaxonomyLoadError(TaxonomyError):
    """Raised when taxonomy cannot be loaded."""


class TaxonomyValidationError(TaxonomyError):
    """Raised when taxonomy validation fails."""


class DuplicateAliasError(TaxonomyValidationError):
    """Raised when duplicate aliases are detected."""


class DuplicateAccountError(TaxonomyValidationError):
    """Raised when duplicate account definitions exist."""


class InvalidDefinitionError(TaxonomyValidationError):
    """Raised when an account definition is invalid."""