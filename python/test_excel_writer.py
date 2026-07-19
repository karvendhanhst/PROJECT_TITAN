import sys
from pathlib import Path

# =====================================================
# PROJECT PATH
# =====================================================

root = Path(__file__).resolve().parent

sys.path.insert(0, str(root))
sys.path.insert(0, str(root / "src"))

# =====================================================
# IMPORTS
# =====================================================

from src1.forecast.forecast_engine import ForecastEngine
from src1.valuation.dcf_engine import DCFEngine
from src1.excel_writer import ExcelWriter

# =====================================================
# FORECAST
# =====================================================

forecast_engine = ForecastEngine()

forecast = forecast_engine.forecast(
    revenue=500000,
    growth=0.12,
    ebit_margin=0.22,
    tax_rate=0.25,
    depreciation_rate=0.02,
    capex_rate=0.04,
    working_capital_rate=0.03,
    years=10
)

# =====================================================
# DCF
# =====================================================

dcf_engine = DCFEngine()

dcf = dcf_engine.calculate(
    forecast=forecast,
    wacc=0.12,
    terminal_growth=0.05,
    cash=100000,
    debt=80000,
    shares=10000
)

# =====================================================
# ASSUMPTIONS
# =====================================================

assumptions = {
    "Revenue Growth": "12%",
    "EBIT Margin": "22%",
    "Tax Rate": "25%",
    "Depreciation Rate": "2%",
    "Capex Rate": "4%",
    "Working Capital Rate": "3%",
    "WACC": "12%",
    "Terminal Growth": "5%"
}

# =====================================================
# WRITE EXCEL
# =====================================================

writer = ExcelWriter()

writer.add_assumptions(assumptions)
writer.add_forecast(forecast)
writer.add_dcf(dcf)

writer.save("Project_Titan_DCF_Model.xlsx")

print("=" * 70)
print("PROJECT TITAN EXCEL MODEL CREATED")
print("=" * 70)
print("File : Project_Titan_DCF_Model.xlsx")
print("=" * 70)