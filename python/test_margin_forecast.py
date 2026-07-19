from src1.forecast.margin_forecast import MarginForecast

engine = MarginForecast()

forecast = engine.forecast(
    gross_margin=0.55,
    ebitda_margin=0.30,
    ebit_margin=0.22,
    net_margin=0.16,
    forecast_years=10
)

print("=" * 80)

for row in forecast:

    print(
        f"Year {row.year:02d} | "
        f"GM {row.gross_margin:.2%} | "
        f"EBITDA {row.ebitda_margin:.2%} | "
        f"EBIT {row.ebit_margin:.2%} | "
        f"Net {row.net_margin:.2%}"
    )

print("=" * 80)