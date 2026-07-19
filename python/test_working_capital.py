from src1.forecast.working_capital import WorkingCapitalForecast

engine = WorkingCapitalForecast()

forecast = engine.forecast(
    receivable_days=60,
    inventory_days=45,
    payable_days=35,
    forecast_years=10
)

print("=" * 90)

for row in forecast:

    print(
        f"Year {row.year:02d} | "
        f"Receivable {row.receivable_days:5.1f} | "
        f"Inventory {row.inventory_days:5.1f} | "
        f"Payable {row.payable_days:5.1f} | "
        f"WC % {row.working_capital_percent:.2%}"
    )

print("=" * 90)