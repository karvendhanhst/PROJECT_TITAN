"""
Project Titan

Module: Metadata
Purpose: Stores company profile information.

Author: Project Titan
Version: 2.0
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Metadata:
    """
    Stores general company information.
    """

    company_name: Optional[str] = None
    ticker: Optional[str] = None
    isin: Optional[str] = None

    exchange: Optional[str] = None

    sector: Optional[str] = None
    industry: Optional[str] = None

    currency: str = "INR"

    reporting_unit: Optional[str] = None

    financial_year_end: Optional[str] = None