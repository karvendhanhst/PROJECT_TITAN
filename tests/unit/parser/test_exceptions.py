from titan.parser.exceptions import (
    LabelMatchError,
    NumberParseError,
    ParserError,
)


def test_exception_hierarchy() -> None:
    assert issubclass(LabelMatchError, ParserError)
    assert issubclass(NumberParseError, ParserError)