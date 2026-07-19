"""
===========================================================
Project Titan - Relative Valuation Engine
===========================================================

Calculates common valuation multiples.

Author : Project Titan
===========================================================
"""

from dataclasses import dataclass


@dataclass
class RelativeValuation:

    pe: float = 0.0

    pb: float = 0.0

    ev_sales: float = 0.0

    ev_ebitda: float = 0.0

    peg: float = 0.0

    dividend_yield: float = 0.0


class RelativeValuationEngine:

    @staticmethod
    def safe_divide(a, b):
        if b in (0, None):
            return 0.0
        return a / b

    def run(
        self,
        market_cap: float,
        enterprise_value: float,
        net_income: float,
        book_value: float,
        revenue: float,
        ebitda: float,
        eps: float,
        share_price: float,
        growth_rate: float,
        dividend_per_share: float,
    ) -> RelativeValuation:

        pe = self.safe_divide(
            share_price,
            eps,
        )

        pb = self.safe_divide(
            market_cap,
            book_value,
        )

        ev_sales = self.safe_divide(
            enterprise_value,
            revenue,
        )

        ev_ebitda = self.safe_divide(
            enterprise_value,
            ebitda,
        )

        peg = self.safe_divide(
            pe,
            growth_rate * 100,
        )

        dividend_yield = self.safe_divide(
            dividend_per_share,
            share_price,
        )

        return RelativeValuation(
            pe=pe,
            pb=pb,
            ev_sales=ev_sales,
            ev_ebitda=ev_ebitda,
            peg=peg,
            dividend_yield=dividend_yield,
        )