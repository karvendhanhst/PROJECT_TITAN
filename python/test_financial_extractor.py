import sys
from pathlib import Path

import pandas as pd

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))

from src1.core.financial_extractor import FinancialExtractor


df = pd.DataFrame({

    "Particulars": [

        "Revenue from Operations",
        "Other Income",
        "Profit After Tax",
        "Borrowings",
        "Cash and Cash Equivalents"

    ],

    "FY2025": [

        "120000",
        "4000",
        "18500",
        "35000",
        "18000"

    ],

    "FY2024": [

        "110000",
        "3500",
        "17200",
        "40000",
        "15000"

    ]

})

extractor = FinancialExtractor()

financials = extractor.extract(df)

print("=" * 70)

for item, values in financials.items():

    print(item)

    for year, value in values.items():

        print(f"   {year:10} {value}")

    print()

print("=" * 70)