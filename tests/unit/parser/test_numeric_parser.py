from decimal import Decimal

from titan.parser.numeric_parser import NumericParser


def test_positive_integer() -> None:
    parser = NumericParser()

    assert parser.parse("1,234") == Decimal("1234")


def test_decimal() -> None:
    parser = NumericParser()

    assert parser.parse("12,345.67") == Decimal("12345.67")


def test_negative_parentheses() -> None:
    parser = NumericParser()

    assert parser.parse("(456)") == Decimal("-456")


def test_negative_sign() -> None:
    parser = NumericParser()

    assert parser.parse("-789") == Decimal("-789")


def test_rupee_symbol() -> None:
    parser = NumericParser()

    assert parser.parse("₹ 12,345") == Decimal("12345")


def test_nil() -> None:
    parser = NumericParser()

    assert parser.parse("NIL") is None


def test_dash() -> None:
    parser = NumericParser()

    assert parser.parse("—") is None


def test_empty() -> None:
    parser = NumericParser()

    assert parser.parse("") is None