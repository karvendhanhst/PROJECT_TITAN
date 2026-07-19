from src1.forecast.forecast_engine import ForecastEngine

engine = ForecastEngine()

forecast = engine.run(

    latest_revenue=100000

)

print("=" * 80)

print("Revenue Forecast :", len(forecast.revenues))

print("Margins          :", len(forecast.margins))

print("Working Capital  :", len(forecast.working_capital))

print("Capex            :", len(forecast.capex))

print("Depreciation     :", len(forecast.depreciation))

print("Balance Sheet    :", len(forecast.balance_sheet))

print("Cash Flow        :", len(forecast.cashflow))

print("=" * 80)