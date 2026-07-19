from src1.processor.growth_engine import GrowthEngine

engine = GrowthEngine()

result = engine.run(
    revenue=[100, 115, 132, 150, 170],
    ebit=[20, 23, 28, 31, 35],
    ebitda=[25, 29, 33, 38, 43],
    net_income=[15, 17, 20, 23, 27],
    eps=[10, 11, 13, 15, 18],
)

print(result)