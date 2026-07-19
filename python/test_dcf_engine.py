import sys
from pathlib import Path

# ==========================================================
# PROJECT PATH
# ==========================================================

root = Path(__file__).resolve().parent

sys.path.insert(0, str(root))
sys.path.insert(0, str(root / "src"))

# ==========================================================
# IMPORTS
# ==========================================================

from src1.forecast.forecast_engine import ForecastEngine
from src1.valuation.discount_factor import DiscountFactor
from src1.valuation.terminal_value import TerminalValue
from src1.valuation.dcf_engine import DCFEngine

# ==========================================================
# FORECAST
# ==========================================================

forecast_engine = ForecastEngine()

forecast = forecast_engine.run(
    latest_revenue=500000,
    forecast_years=10
)

# ==========================================================
# FCFF
# ==========================================================

fcff = [x.fcff for x in forecast.cashflow]

# ==========================================================
# DISCOUNT FACTORS
# ==========================================================

discount_engine = DiscountFactor()

discount_rows = discount_engine.calculate(
    wacc=0.12,
    forecast_years=10
)

discount_factors = [x.factor for x in discount_rows]

# ==========================================================
# TERMINAL VALUE
# ==========================================================

terminal_engine = TerminalValue()

terminal = terminal_engine.calculate(
    final_fcff=fcff[-1],
    wacc=0.12,
    terminal_growth=0.04
)

# ==========================================================
# DCF
# ==========================================================

dcf_engine = DCFEngine()

result = dcf_engine.run(
    fcff=fcff,
    discount_factors=discount_factors,
    terminal_value=terminal.terminal_value,
    net_debt=80000,
    shares_outstanding=10000,
    market_price=35
)

# ==========================================================
# OUTPUT
# ==========================================================

print("=" * 80)
print("PROJECT TITAN - DCF ENGINE")
print("=" * 80)

print()

print("Enterprise Value")
print(f"{result.enterprise_value:,.2f}")

print()

print("Equity Value")
print(f"{result.equity_value:,.2f}")

print()

print("Intrinsic Value Per Share")
print(f"{result.intrinsic_value_per_share:,.2f}")

print()

print("PV of Terminal Value")
print(f"{result.pv_terminal_value:,.2f}")

print()

print("Total PV FCFF")
print(f"{result.total_pv_fcff:,.2f}")

print()

print("Margin of Safety")
print(f"{result.margin_of_safety*100:.2f}%")

print()

print("PV FCFF")

for i, value in enumerate(result.pv_fcff, start=1):
    print(f"Year {i:02d} : {value:,.2f}")

print()

print("=" * 80)
print("DCF ENGINE TEST COMPLETED")
print("=" * 80)