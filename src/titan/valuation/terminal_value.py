"""
Project Titan

Terminal Value Engine
"""

from dataclasses import dataclass


@dataclass(slots=True)
class TerminalValueResult:

    final_fcff: float

    terminal_growth: float

    wacc: float

    terminal_value: float


class TerminalValue:

    def calculate(

        self,

        final_fcff: float,

        wacc: float,

        terminal_growth: float

    ) -> TerminalValueResult:

        if wacc <= terminal_growth:

            raise ValueError(

                "WACC must be greater than Terminal Growth"

            )

        fcff_next = final_fcff * (1 + terminal_growth)

        terminal_value = (

            fcff_next

            /

            (wacc - terminal_growth)

        )

        return TerminalValueResult(

            final_fcff=final_fcff,

            terminal_growth=terminal_growth,

            wacc=wacc,

            terminal_value=terminal_value

        )