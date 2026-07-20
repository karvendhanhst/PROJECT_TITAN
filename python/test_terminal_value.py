from titan.valuation.terminal_value import TerminalValue

engine = TerminalValue()

result = engine.calculate(

    final_fcff=25000,

    wacc=0.12,

    terminal_growth=0.04

)

print("=" * 70)

print("Final FCFF       :", result.final_fcff)

print("Terminal Growth  :", result.terminal_growth)

print("WACC             :", result.wacc)

print("Terminal Value   :", round(result.terminal_value, 2))

print("=" * 70)
