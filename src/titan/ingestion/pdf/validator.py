"""
===========================================================
Project Titan - PDF Validator
===========================================================

Validate PDF documents before they enter the ingestion
pipeline.

Responsibilities
----------------
- Verify file exists
- Verify file extension
- Verify file is not empty
- Verify PDF can be opened
- Verify PDF is not encrypted
- Verify PDF contains at least one page
===========================================================
"""

from __future__ import annotations

from pathlib import Path

import fitz  # PyMuPDF

from titan.core.logger import get_logger
from titan.ingestion.pdf.exceptions import PDFValidationError

logger = get_logger(__name__)


class PDFValidator:
    """
    Validate PDF documents before processing.
    """

    VALID_EXTENSION = ".pdf"

    def validate(self, pdf_path: Path) -> None:
        """
        Validate a PDF document.

        Parameters
        ----------
        pdf_path
            Path to the PDF file.

        Raises
        ------
        PDFValidationError
            If validation fails.
        """

        self._validate_exists(pdf_path)
        self._validate_extension(pdf_path)
        self._validate_not_empty(pdf_path)
        self._validate_document(pdf_path)

    def _validate_exists(self, pdf_path: Path) -> None:
        if not pdf_path.exists():
            raise PDFValidationError(
                f"PDF file does not exist: {pdf_path}"
            )

    def _validate_extension(self, pdf_path: Path) -> None:
        if pdf_path.suffix.lower() != self.VALID_EXTENSION:
            raise PDFValidationError(
                f"Unsupported file type: {pdf_path.suffix}"
            )

    def _validate_not_empty(self, pdf_path: Path) -> None:
        if pdf_path.stat().st_size == 0:
            raise PDFValidationError(
                "PDF file is empty."
            )

    def _validate_document(self, pdf_path: Path) -> None:
        try:
            with fitz.open(pdf_path) as document:

                if document.is_encrypted:
                    raise PDFValidationError(
                        "Encrypted PDFs are not supported."
                    )

                if document.page_count == 0:
                    raise PDFValidationError(
                        "PDF contains no pages."
                    )

        except PDFValidationError:
            raise

        except Exception as exc:
            logger.exception("PDF validation failed.")

            raise PDFValidationError(
                f"Invalid or corrupted PDF: {pdf_path}"
            ) from exc