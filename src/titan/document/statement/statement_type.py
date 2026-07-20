"""
Statement types detected in annual reports.
"""

from __future__ import annotations

from enum import Enum


class StatementType(str, Enum):
    """Supported financial statement types."""

    INCOME_STATEMENT = "Income Statement"
    BALANCE_SHEET = "Balance Sheet"
    CASH_FLOW_STATEMENT = "Cash Flow Statement"
    NOTES = "Notes"
    MANAGEMENT_DISCUSSION = "Management Discussion and Analysis"
    AUDITOR_REPORT = "Auditor Report"
    OTHER = "Other"