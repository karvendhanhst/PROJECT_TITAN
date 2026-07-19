from src1.processor.ratio_engine import RatioEngine

engine = RatioEngine()

result = engine.run(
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

print(result)