from src1.forecast.revenue_forecast import RevenueForecast

engine = RevenueForecast()

cagr = engine.calculate_cagr(
    start_revenue=100000,
    end_revenue=200000,
    years=5
)

print("=" * 70)
print("Historical CAGR :", round(cagr * 100, 2), "%")
print("=" * 70)

forecast = engine.forecast(
    latest_revenue=250000,
    initial_growth=0.15,
    fade=0.01,
    forecast_years=10
)

for row in forecast:

    print(
        f"Year {row.year:02d} | "
        f"Growth {row.growth_rate*100:5.2f}% | "
        f"Revenue {row.revenue:,.2f}"
    )