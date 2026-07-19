"""
Institutional Financial Statement Dictionary
Maps different company reporting names into one standard field.
"""


FINANCIAL_DICTIONARY = {

    # ============================================================
    # INCOME STATEMENT
    # ============================================================

    "Revenue": [
        "Revenue",
        "Sales",
        "Net Sales",
        "Revenue From Operations",
        "Operating Revenue",
        "Income From Operations",
        "Turnover",
        "Total Revenue",
        "Gross Revenue"
    ],

    "COGS": [
        "Cost Of Goods Sold",
        "Cost of Sales",
        "Cost of Revenue",
        "Cost Of Materials Consumed",
        "Cost of Products Sold",
        "Direct Costs"
    ],

    "Gross Profit": [
        "Gross Profit",
        "Gross Income"
    ],

    "SG&A": [
        "Selling General Administrative",
        "Selling And Administrative Expense",
        "General And Administrative",
        "SG&A",
        "Administrative Expenses",
        "Selling Expenses"
    ],

    "EBITDA": [
        "EBITDA",
        "Operating Profit Before Depreciation",
        "Operating EBITDA"
    ],

    "EBIT": [
        "EBIT",
        "Operating Profit",
        "Operating Income",
        "Profit Before Interest And Tax"
    ],

    "Depreciation": [
        "Depreciation",
        "Depreciation And Amortization",
        "Depreciation Expense",
        "D&A"
    ],

    "Interest Expense": [
        "Interest Expense",
        "Finance Cost",
        "Finance Costs",
        "Borrowing Cost"
    ],

    "PBT": [
        "Profit Before Tax",
        "Earnings Before Tax",
        "PBT"
    ],

    "Tax": [
        "Income Tax",
        "Income Tax Expense",
        "Provision For Tax",
        "Current Tax"
    ],

    "Net Income": [
        "Net Income",
        "PAT",
        "Profit After Tax",
        "Net Profit",
        "Net Earnings"
    ],


    # ============================================================
    # BALANCE SHEET
    # ============================================================

    "Cash": [
        "Cash",
        "Cash And Cash Equivalents",
        "Cash Equivalents",
        "Cash Balance"
    ],

    "Receivables": [
        "Trade Receivables",
        "Accounts Receivable",
        "Receivables",
        "Debtors"
    ],

    "Inventory": [
        "Inventory",
        "Inventories",
        "Stock In Trade",
        "Finished Goods"
    ],

    "Current Assets": [
        "Current Assets",
        "Total Current Assets"
    ],

    "PPE": [
        "Property Plant Equipment",
        "Net PPE",
        "Gross PPE",
        "Fixed Assets",
        "Property Plant And Equipment"
    ],

    "Total Assets": [
        "Total Assets"
    ],

    "Payables": [
        "Accounts Payable",
        "Trade Payables",
        "Payables",
        "Creditors"
    ],

    "Current Liabilities": [
        "Current Liabilities",
        "Total Current Liabilities"
    ],

    "Debt": [
        "Total Debt",
        "Borrowings",
        "Long Term Debt",
        "Short Term Debt",
        "Lease Liabilities"
    ],

    "Equity": [
        "Total Equity",
        "Shareholders Equity",
        "Stockholders Equity",
        "Equity"
    ],


    # ============================================================
    # CASH FLOW
    # ============================================================

    "Operating Cash Flow": [
        "Operating Cash Flow",
        "Cash Flow From Operations",
        "Net Cash Provided By Operating Activities",
        "Cash From Operating Activities"
    ],

    "Capex": [
        "Capital Expenditure",
        "Capital Expenditures",
        "Purchase Of PPE",
        "Purchase Of Property Plant Equipment",
        "CapEx"
    ],

    "Free Cash Flow": [
        "Free Cash Flow",
        "FCFF",
        "FCF"
    ],


    # ============================================================
    # MARKET
    # ============================================================

    "Shares Outstanding": [
        "Shares Outstanding",
        "Ordinary Shares Number",
        "Share Issued",
        "Common Shares Outstanding"
    ],


    "Market Cap": [
        "Market Cap",
        "Market Capitalization"
    ]

}