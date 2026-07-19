from dataclasses import dataclass, field
from typing import List


@dataclass(slots=True)
class CompanyProfile:
    name: str = ""
    ticker: str = ""
    sector: str = ""
    industry: str = ""
    country: str = ""
    currency: str = ""
    exchange: str = ""


@dataclass(slots=True)
class MarketData:
    current_price: float = 0.0
    market_cap: float = 0.0
    enterprise_value: float = 0.0
    shares_outstanding: float = 0.0
    beta: float = 0.0
    week_52_high: float = 0.0
    week_52_low: float = 0.0


@dataclass(slots=True)
class IncomeStatement:
    years: List[int] = field(default_factory=list)

    revenue: List[float] = field(default_factory=list)
    gross_profit: List[float] = field(default_factory=list)

    ebitda: List[float] = field(default_factory=list)
    ebit: List[float] = field(default_factory=list)

    net_income: List[float] = field(default_factory=list)
    eps: List[float] = field(default_factory=list)

    interest_expense: List[float] = field(default_factory=list)
    tax_expense: List[float] = field(default_factory=list)


@dataclass(slots=True)
class BalanceSheet:
    years: List[int] = field(default_factory=list)

    cash: List[float] = field(default_factory=list)
    debt: List[float] = field(default_factory=list)

    equity: List[float] = field(default_factory=list)
    total_assets: List[float] = field(default_factory=list)

    current_assets: List[float] = field(default_factory=list)
    current_liabilities: List[float] = field(default_factory=list)

    inventory: List[float] = field(default_factory=list)
    receivables: List[float] = field(default_factory=list)
    payables: List[float] = field(default_factory=list)


@dataclass(slots=True)
class CashFlowStatement:
    years: List[int] = field(default_factory=list)

    operating_cash_flow: List[float] = field(default_factory=list)
    investing_cash_flow: List[float] = field(default_factory=list)
    financing_cash_flow: List[float] = field(default_factory=list)

    capex: List[float] = field(default_factory=list)
    depreciation: List[float] = field(default_factory=list)
    free_cash_flow: List[float] = field(default_factory=list)


@dataclass(slots=True)
class HistoricalPrices:
    dates: List[str] = field(default_factory=list)

    open: List[float] = field(default_factory=list)
    high: List[float] = field(default_factory=list)
    low: List[float] = field(default_factory=list)
    close: List[float] = field(default_factory=list)

    volume: List[int] = field(default_factory=list)


@dataclass(slots=True)
class FinancialStatements:
    profile: CompanyProfile = field(default_factory=CompanyProfile)
    market: MarketData = field(default_factory=MarketData)

    income: IncomeStatement = field(default_factory=IncomeStatement)
    balance: BalanceSheet = field(default_factory=BalanceSheet)
    cashflow: CashFlowStatement = field(default_factory=CashFlowStatement)

    prices: HistoricalPrices = field(default_factory=HistoricalPrices)