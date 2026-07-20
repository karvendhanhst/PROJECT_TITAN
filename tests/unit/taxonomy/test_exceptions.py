from titan.taxonomy.exceptions import (
    DuplicateAliasError,
    DuplicateAccountError,
    InvalidDefinitionError,
    TaxonomyError,
    TaxonomyLoadError,
    TaxonomyValidationError,
)


def test_exception_hierarchy() -> None:
    assert issubclass(TaxonomyLoadError, TaxonomyError)
    assert issubclass(TaxonomyValidationError, TaxonomyError)
    assert issubclass(DuplicateAliasError, TaxonomyValidationError)
    assert issubclass(DuplicateAccountError, TaxonomyValidationError)
    assert issubclass(InvalidDefinitionError, TaxonomyValidationError)