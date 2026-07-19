from src1.processor.growth_engine import GrowthEngine
from src1.processor.ratio_engine import RatioEngine
from src1.processor.quality_engine import QualityEngine
from src1.processor.assumption_builder import AssumptionBuilder


growth = GrowthEngine().run(
    revenue=[100,115,132,150,170],
    ebit=[20,23,28,31,35],
    ebitda=[25,29,33,38,43],
    net_income=[15,17,20,23,27],
    eps=[10,11,13,15,18],
)

ratios = RatioEngine().run(
    revenue=1000,
    gross_profit=450,
    ebitda=250,
    ebit=200,
    net_income=150,
    total_assets=1200,
    fixed_assets=500,
    shareholders_equity=700,
    invested_capital=900,
    current_assets=400,
    inventory=80,
    current_liabilities=200,
    total_debt=250,
    cash=50,
    interest_expense=20,
    accounts_receivable=120,
    accounts_payable=90,
    capex=60,
    depreciation=45,
    operating_cashflow=180,
    free_cashflow=140,
    tax_expense=50,
    profit_before_tax=200,
)

quality = QualityEngine().run(
    growth,
    ratios,
)

builder = AssumptionBuilder()

assumptions = builder.run(
    growth,
    ratios,
    quality,
)

print(assumptions)