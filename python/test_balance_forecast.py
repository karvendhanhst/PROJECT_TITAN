from src1.forecast.balance_forecast import BalanceForecast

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

receivable_days = [
    60,59,58,57,56,
    55,54,53,52,51
]

inventory_days = [
    45,44,43,42,41,
    40,39,38,37,36
]

ppe = [
    51000,
    52320,
    53966,
    55948,
    58274,
    60959,
    64017,
    67464,
    71322,
    75611
]

engine = BalanceForecast()

forecast = engine.forecast(

    revenues=revenues,

    receivable_days=receivable_days,

    inventory_days=inventory_days,

    ending_ppe=ppe,

    debt=30000,

    equity=70000

)

print("="*120)

for row in forecast:

    print(

        f"Year {row.year:02d} | "

        f"Assets {row.total_assets:,.0f} | "

        f"Debt {row.debt:,.0f} | "

        f"Equity {row.equity:,.0f}"

    )

print("="*120)