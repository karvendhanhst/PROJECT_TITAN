from src1.forecast.capex_forecast import CapexForecast

revenues = [
    100000,
    108000,
    116640,
    125971,
    136049,
    146933,
    158688,
    171383,
    185094,
    199902
]

engine = CapexForecast()

forecast = engine.forecast(
    revenues=revenues,
    capex_percent=0.05
)

print("=" * 80)

for row in forecast:

    print(
        f"Year {row.year:02d} | "
        f"Revenue {row.revenue:,.0f} | "
        f"Capex {row.capex:,.0f}"
    )

print("=" * 80)