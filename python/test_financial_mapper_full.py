import pandas as pd

from src1.mapper.financial_mapper import FinancialMapper
from src1.models.metadata import Metadata

# ==========================================================
# Income Statement
# ==========================================================

income_df = pd.DataFrame({

    "Particulars":[

        "Revenue from Operations",

        "Other Income",

        "Profit After Tax",

        "EPS"

    ],

    "FY2024":[

        250000,

        1200,

        21000,

        42.5

    ],

    "FY2025":[

        285000,

        1500,

        23000,

        46.8

    ]

})

# ==========================================================
# Balance Sheet
# ==========================================================

balance_df = pd.DataFrame({

    "Particulars":[

        "Cash and Cash Equivalents",

        "Trade Receivables",

        "Inventory",

        "Property Plant Equipment",

        "Total Assets",

        "Total Debt",

        "Share Capital",

        "Reserves",

        "Total Equity"

    ],

    "FY2024":[

        15000,

        28000,

        12000,

        70000,

        350000,

        65000,

        400,

        180000,

        180400

    ],

    "FY2025":[

        18000,

        31000,

        13500,

        76000,

        390000,

        60000,

        400,

        205000,

        205400

    ]

})

# ==========================================================
# Cash Flow
# ==========================================================

cashflow_df = pd.DataFrame({

    "Particulars":[

        "Operating Cash Flow",

        "Investing Cash Flow",

        "Financing Cash Flow",

        "Capital Expenditure",

        "Free Cash Flow"

    ],

    "FY2024":[

        42000,

        -15000,

        -8000,

        12000,

        30000

    ],

    "FY2025":[

        52000,

        -17000,

        -6000,

        14000,

        38000

    ]

})

# ==========================================================
# Metadata
# ==========================================================

metadata = Metadata(

    company_name="Infosys",

    ticker="INFY"

)

# ==========================================================
# Run Mapper
# ==========================================================

mapper = FinancialMapper()

company = mapper.map(

    income_df,

    balance_df,

    cashflow_df,

    metadata

)

# ==========================================================
# Output
# ==========================================================

print("="*70)

print(company.metadata)

print("="*70)

print()

print("INCOME STATEMENTS")

for item in company.income_statements:

    print(item)

print()

print("BALANCE SHEETS")

for item in company.balance_sheets:

    print(item)

print()

print("CASH FLOWS")

for item in company.cashflow_statements:

    print(item)

print()

print("="*70)