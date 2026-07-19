from src1.forecast.depreciation_forecast import DepreciationForecast

capex = [
    5000,
    5400,
    5832,
    6299,
    6802,
    7347,
    7934,
    8569,
    9255,
    9995
]

engine = DepreciationForecast()

forecast = engine.forecast(
    beginning_ppe=50000,
    capex=capex,
    depreciation_rate=0.08
)

print("=" * 90)

for row in forecast:

    print(
        f"Year {row.year:02d} | "
        f"Beginning PPE {row.beginning_ppe:,.0f} | "
        f"Depreciation {row.depreciation:,.0f} | "
        f"Ending PPE {row.ending_ppe:,.0f}"
    )

print("=" * 90)