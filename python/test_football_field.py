from src1.valuation.football_field import *

engine = FootballFieldEngine()

result = engine.run(

    [

        ValuationRange(
            "DCF",
            1450,
            1650,
            1850,
        ),

        ValuationRange(
            "P/E",
            1500,
            1600,
            1700,
        ),

        ValuationRange(
            "EV/EBITDA",
            1525,
            1680,
            1820,
        ),

        ValuationRange(
            "EV/Sales",
            1400,
            1550,
            1700,
        ),

        ValuationRange(
            "P/B",
            1350,
            1500,
            1650,
        ),

    ]

)

for valuation in result.valuations:

    print(valuation)