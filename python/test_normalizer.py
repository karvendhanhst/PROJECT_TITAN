from pathlib import Path
import sys

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))

from python.config.normalizer import FinancialNormalizer

normalizer = FinancialNormalizer()

tests = [

    "Revenue from Operations",
    "Net Sales",
    "Sales",
    "Turnover",
    "Income from Operations",

    "Profit After Tax",
    "Net Profit",
    "Profit for the Year",

    "Cash and Cash Equivalents",

    "Borrowings",

    "Property Plant and Equipment"

]

print("=" * 60)

for item in tests:

    print(f"{item:40} --> {normalizer.normalize(item)}")

print("=" * 60)