from src1.mapper.statement_mapper import StatementMapper

mapper = StatementMapper()

tests = [

    "Revenue",

    "Revenue From Operations",

    "Operating Revenue",

    "Sales",

    "Total Revenue",

    "Operating Income",

    "EBIT",

    "Capital Expenditure",

    "Cash And Cash Equivalents",

    "Accounts Payable",

    "Trade Receivables",

    "Random Value"

]

print("=" * 80)

for item in tests:

    result = mapper.map_name(item)

    print(f"{item:35} ---> {result}")

print("=" * 80)