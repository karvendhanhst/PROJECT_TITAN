"""
===========================================================
Project Titan - Growth Engine
===========================================================

Calculates historical growth metrics.

Author : Project Titan
"""

from statistics import mean, median, pstdev

from src1.models.historical_model import GrowthMetrics


class GrowthEngine:
    """Calculates historical growth statistics."""

    @staticmethod
    def calculate_growth(values):
        """
        Calculate Year-over-Year (YoY) growth.

        Formula:
            (Current - Previous) / Previous
        """

        growth = []

        if len(values) < 2:
            return growth

        for i in range(1, len(values)):

            previous = values[i - 1]
            current = values[i]

            if previous in (0, None):
                growth.append(0.0)
            else:
                growth.append((current - previous) / abs(previous))

        return growth

    @staticmethod
    def calculate_cagr(values):
        """
        Calculate CAGR.

        Formula:
            (Ending / Beginning)^(1/n) - 1
        """

        if len(values) < 2:
            return 0.0

        beginning = values[0]
        ending = values[-1]
        periods = len(values) - 1

        if beginning <= 0 or ending <= 0:
            return 0.0

        return (ending / beginning) ** (1 / periods) - 1

    @staticmethod
    def weighted_average(values):
        """
        Gives more importance to recent years.
        """

        if not values:
            return 0.0

        weights = list(range(1, len(values) + 1))

        numerator = sum(v * w for v, w in zip(values, weights))
        denominator = sum(weights)

        return numerator / denominator

    def run(
        self,
        revenue,
        ebit,
        ebitda,
        net_income,
        eps,
    ) -> GrowthMetrics:

        revenue_growth = self.calculate_growth(revenue)
        ebit_growth = self.calculate_growth(ebit)
        ebitda_growth = self.calculate_growth(ebitda)
        net_growth = self.calculate_growth(net_income)
        eps_growth = self.calculate_growth(eps)

        all_growth = revenue_growth

        if all_growth:
            avg = mean(all_growth)
            med = median(all_growth)
            weighted = self.weighted_average(all_growth)
            volatility = pstdev(all_growth)
        else:
            avg = med = weighted = volatility = 0.0

        return GrowthMetrics(

            revenue_growth=revenue_growth,
            revenue_cagr=self.calculate_cagr(revenue),

            ebit_growth=ebit_growth,
            ebit_cagr=self.calculate_cagr(ebit),

            ebitda_growth=ebitda_growth,
            ebitda_cagr=self.calculate_cagr(ebitda),

            net_income_growth=net_growth,
            net_income_cagr=self.calculate_cagr(net_income),

            eps_growth=eps_growth,
            eps_cagr=self.calculate_cagr(eps),

            average_growth=avg,
            median_growth=med,
            weighted_growth=weighted,
            growth_volatility=volatility,
        )