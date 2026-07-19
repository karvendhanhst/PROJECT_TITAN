from src1.extraction.yahoo_fetcher import YahooFetcher

fetcher = YahooFetcher()

income = fetcher.fetch_income_statement("INFY.NS")
balance = fetcher.fetch_balance_sheet("INFY.NS")
cashflow = fetcher.fetch_cashflow("INFY.NS")
profile = fetcher.fetch_company_profile("INFY.NS")

print("=" * 80)

print("Company :", profile.get("longName"))

print()

print("Income Statement")
print(income.head())

print()

print("Balance Sheet")
print(balance.head())

print()

print("Cash Flow")
print(cashflow.head())

print("=" * 80)