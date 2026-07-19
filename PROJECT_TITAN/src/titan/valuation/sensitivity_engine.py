"""
===========================================================
Project Titan - Sensitivity Engine
===========================================================

Creates a DCF sensitivity table by varying
WACC and Terminal Growth Rate.

Author : Project Titan
===========================================================
"""

from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class SensitivityResult:
    """
    Stores the sensitivity analysis matrix.
    """

    wacc_values: List[float] = field(default_factory=list)
    terminal_growth_values: List[float] = field(default_factory=list)

    matrix: Dict[float, Dict[float, float]] = field(default_factory=dict)


class SensitivityEngine:
    """
    Calculates valuation sensitivity.
    """

    @staticmethod
    def terminal_value(
        fcff: float,
        wacc: float,
        terminal_growth: float,
    ) -> float:

        if wacc <= terminal_growth:
            return 0.0

        return fcff * (1 + terminal_growth) / (wacc - terminal_growth)

    def run(
        self,
        terminal_fcff: float,
        discount_factor: float,
        wacc_values: List[float],
        terminal_growth_values: List[float],
    ) -> SensitivityResult:

        matrix = {}

        for wacc in wacc_values:

            matrix[wacc] = {}

            for g in terminal_growth_values:

                tv = self.terminal_value(
                    terminal_fcff,
                    wacc,
                    g,
                )

                present_value = tv * discount_factor

                matrix[wacc][g] = round(
                    present_value,
                    2,
                )

        return SensitivityResult(
            wacc_values=wacc_values,
            terminal_growth_values=terminal_growth_values,
            matrix=matrix,
        )