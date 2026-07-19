"""
===========================================================
Project Titan - PDF Models
===========================================================

Data models representing a PDF document and its pages.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True, frozen=True)
class PDFPage:
    """
    Represents a single page extracted from a PDF.
    """

    page_number: int
    text: str


@dataclass(slots=True, frozen=True)
class PDFDocument:
    """
    Represents an extracted PDF document.
    """

    file_name: str
    page_count: int
    pages: tuple[PDFPage, ...]
    metadata: dict[str, str] = field(default_factory=dict)