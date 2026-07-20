"""
===========================================================
Project Titan
Statement Detection Package
===========================================================

Provides utilities to detect financial statement headings
and classify text blocks within annual reports.

Author: Project Titan
"""

from .heading_detector import HeadingDetector
from .keyword_engine import KeywordEngine

__all__ = [
    "HeadingDetector",
    "KeywordEngine",
]