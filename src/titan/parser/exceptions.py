"""
Exceptions for statement parsing.
"""


class ParserError(Exception):
    """Base parser exception."""


class LabelMatchError(ParserError):
    """Unable to match financial label."""


class NumberParseError(ParserError):
    """Unable to parse numeric value."""