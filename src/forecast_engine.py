import sys
from pathlib import Path

# --------------------------------------------------
# Project Path
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent

sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from src1.forecast.forecast_engine import ForecastEngine


engine = ForecastEngine()

forecast = engine.forecast(
    revenue=500000,
    growth=0.12,
    ebit_margin=0.22,
    tax_rate=0.25,
    depreciation_rate=0.02,
    capex_rate=0.025,
    working_capital_rate=0.04,
    years=10,
)

print("=" * 120)
print("PROJECT TITAN - FORECAST ENGINE TEST")
print("=" * 120)

print(
    f"{'Year':<6}"
    f"{'Revenue':>15}"
    f"{'Growth%':>12}"
    f"{'EBIT':>15}"
    f"{'NOPAT':>15}"
    f"{'Dep':>12}"
    f"{'Capex':>12}"
    f"{'ΔWC':>12}"
    f"{'FCF':>15}"
)

print("=" * 120)

for y in forecast:

    print(
        f"{y.year:<6}"
        f"{y.revenue:>15,.0f}"
        f"{y.growth:>12.2f}"
        f"{y.ebit:>15,.0f}"
        f"{y.nopat:>15,.0f}"
        f"{y.depreciation:>12,.0f}"
        f"{y.capex:>12,.0f}"
        f"{y.change_wc:>12,.0f}"
        f"{y.free_cash_flow:>15,.0f}"
    )

print("=" * 120)
print("Forecast Engine Test Completed")
print("=" * 120)