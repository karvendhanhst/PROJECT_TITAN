"""
===========================================================
Project Titan - PDF Metadata
===========================================================

Extract metadata from PDF documents.

Responsibilities
----------------
- Extract document metadata
- Return strongly typed metadata model
===========================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import fitz  # PyMuPDF

from titan.core.logger import get_logger
from titan.ingestion.pdf.exceptions import PDFMetadataError

logger = get_logger(__name__)


@dataclass(frozen=True, slots=True)
class PDFMetadata:
    """
    Metadata extracted from a PDF document.
    """

    title: str | None
    author: str | None
    subject: str | None
    keywords: str | None
    creator: str | None
    producer: str | None
    creation_date: str | None
    modification_date: str | None
    page_count: int


class PDFMetadataExtractor:
    """
    Extract metadata from PDF documents.
    """

    def extract(self, pdf_path: Path) -> PDFMetadata:
        """
        Extract PDF metadata.

        Parameters
        ----------
        pdf_path
            Path to the PDF document.

        Returns
        -------
        PDFMetadata
        """

        try:
            with fitz.open(pdf_path) as document:

                metadata = document.metadata

                return PDFMetadata(
                    title=metadata.get("title"),
                    author=metadata.get("author"),
                    subject=metadata.get("subject"),
                    keywords=metadata.get("keywords"),
                    creator=metadata.get("creator"),
                    producer=metadata.get("producer"),
                    creation_date=metadata.get("creationDate"),
                    modification_date=metadata.get("modDate"),
                    page_count=document.page_count,
                )

        except Exception as exc:
            logger.exception(
                "Failed to extract metadata from %s",
                pdf_path,
            )

            raise PDFMetadataError(
                f"Failed to extract metadata: {pdf_path}"
            ) from exc