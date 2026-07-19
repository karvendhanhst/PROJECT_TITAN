from src1.forecast.cashflow_forecast import CashFlowForecast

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

ebit_margin = [
    0.22,
    0.218,
    0.216,
    0.214,
    0.212,
    0.210,
    0.208,
    0.206,
    0.204,
    0.202
]

depreciation = [
    4000,
    4080,
    4186,
    4317,
    4476,
    4662,
    4877,
    5121,
    5397,
    5706
]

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

working_capital = [
    0.1918,
    0.1836,
    0.1753,
    0.1671,
    0.1589,
    0.1507,
    0.1425,
    0.1342,
    0.1260,
    0.1178
]

engine = CashFlowForecast()

forecast = engine.forecast(
    revenues,
    ebit_margin,
    tax_rate=0.25,
    depreciation=depreciation,
    capex=capex,
    working_capital_percent=working_capital
)

print("=" * 120)

for row in forecast:
    print(
        f"Year {row.year:02d} | "
        f"EBIT {row.ebit:,.0f} | "
        f"NOPAT {row.nopat:,.0f} | "
        f"FCFF {row.fcff:,.0f}"
    )

print("=" * 120)