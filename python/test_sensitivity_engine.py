from src1.valuation.sensitivity_engine import SensitivityEngine

engine = SensitivityEngine()

result = engine.run(

    terminal_fcff=500,

    discount_factor=0.3855,

 
    wacc_values=[
        0.09,
        0.10,
        0.11,
        0.12,
    ],

    
    terminal_growth_values=[
        0.02,
        0.03,
        0.04,
    ],

)

print()

print("Sensitivity Matrix")

print("=" * 60)

for wacc in result.wacc_values:

    print()

    print(f"WACC : {wacc:.0%}")

    for g in result.terminal_growth_values:

        print(
            f"   TG {g:.0%} : {result.matrix[wacc][g]:,.2f}"
        )