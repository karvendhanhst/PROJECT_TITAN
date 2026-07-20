"""
===========================================================
Project Titan - Company Models
===========================================================

Purpose
-------
Defines the company metadata used throughout Project Titan.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date

from titan.core.enums import CompanySize, Currency, Exchange


@dataclass(slots=True, frozen=True)
class Company:
    """
    Represents a publicly listed company.
    """

    name: str
    ticker: str
    isin: str | None = None

    exchange: Exchange = Exchange.NSE
    currency: Currency = Currency.INR

    sector: str | None = None
    industry: str | None = None

    company_size: CompanySize | None = None

    country: str = "India"

    fiscal_year_end: date | None = None

    website: str | None = None