from src1.valuation.relative_valuation import RelativeValuationEngine

engine = RelativeValuationEngine()

result = engine.run(

    market_cap=50000,

    enterprise_value=52000,

    net_income=2500,

    book_value=15000,

    revenue=30000,

    ebitda=5000,

    eps=25,

    share_price=500,

    growth_rate=0.15,

    dividend_per_share=12,

)

print(result)