"""
===========================================================
Project Titan - PDF Extractor
===========================================================

Purpose
-------
Extract text from PDF documents and convert them into
PDFDocument models.

Responsibilities
----------------
- Open PDF documents
- Extract page text
- Return strongly typed models
- Raise meaningful exceptions
===========================================================
"""

from __future__ import annotations

from pathlib import Path

import fitz  # PyMuPDF

from titan.core.logger import get_logger
from titan.models.pdf import PDFDocument, PDFPage


logger = get_logger(__name__)


class PDFExtractor:
    """
    Extract text from PDF documents.
    """

    def extract(self, pdf_path: Path) -> PDFDocument:
        """
        Extract all pages from a PDF.

        Parameters
        ----------
        pdf_path:
            Path to the PDF file.

        Returns
        -------
        PDFDocument
        """

        if not pdf_path.exists():
            raise FileNotFoundError(f"PDF not found: {pdf_path}")

        logger.info("Opening PDF: %s", pdf_path)

        document = fitz.open(pdf_path)

        pages: list[PDFPage] = []

        try:
            for page_number, page in enumerate(document, start=1):

                text = page.get_text("text")

                pages.append(
                    PDFPage(
                        page_number=page_number,
                        text=text,
                    )
                )

            logger.info(
                "Successfully extracted %d pages.",
                len(pages),
            )

            return PDFDocument(
                file_name=pdf_path.name,
                page_count=len(pages),
                pages=tuple(pages),
                metadata={},
            )

        finally:
            document.close()