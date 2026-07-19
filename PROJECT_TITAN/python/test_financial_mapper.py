from src.extraction.yahoo_fetcher import YahooFetcher
from src.mapper.financial_mapper import FinancialMapper

fetcher = YahooFetcher()
mapper = FinancialMapper()

income = fetcher.fetch_income_statement("INFY.NS")

mapped = mapper.map_statement(income)

print("=" * 80)

for key, value in mapped.items():

    print(key)

    print(value)

    print()

print("=" * 80)