"""
Parses financial statement numeric values.
"""

from __future__ import annotations

from decimal import Decimal


class NumericParser:
    """
    Converts financial statement values into Decimal.
    """

    _EMPTY_VALUES = {
        "",
        "-",
        "—",
        "–",
        "NIL",
        "Nil",
        "nil",
        "NA",
        "N/A",
    }

    def parse(
        self,
        value: str,
    ) -> Decimal | None:
        """
        Parse a financial value.

        Returns None when the value represents an empty cell.
        """

        value = value.strip()

        if value in self._EMPTY_VALUES:
            return None

        value = value.replace(",", "")
        value = value.replace("₹", "")
        value = value.strip()

        if value.startswith("(") and value.endswith(")"):
            value = "-" + value[1:-1]

        return Decimal(value)