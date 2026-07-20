from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from mapper.statement_mapper import StatementMapper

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
