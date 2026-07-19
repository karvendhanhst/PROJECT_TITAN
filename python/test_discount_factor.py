from src1.valuation.discount_factor import DiscountFactor

engine = DiscountFactor()

result = engine.calculate(

    wacc=0.12,

    forecast_years=10

)

print("=" * 70)

for row in result:

    print(

        f"Year {row.year:02d} | Discount Factor {row.factor:.4f}"

    )

print("=" * 70)