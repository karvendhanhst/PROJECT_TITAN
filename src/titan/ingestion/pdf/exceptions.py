"""
===========================================================
Project Titan - PDF Exceptions
===========================================================

Custom exceptions for the PDF ingestion pipeline.

The rest of Titan should depend only on these exceptions
and never directly on PyMuPDF or other third-party libraries.
"""

from __future__ import annotations


class PDFError(Exception):
    """
    Base exception for all PDF-related errors.
    """


class PDFValidationError(PDFError):
    """
    Raised when a PDF fails validation.

    Examples
    --------
    - File does not exist
    - Invalid extension
    - Empty file
    - Corrupted document
    - Password-protected document
    """


class PDFExtractionError(PDFError):
    """
    Raised when page text cannot be extracted.
    """


class PDFMetadataError(PDFError):
    """
    Raised when document metadata cannot be extracted.
    """


class PDFTableExtractionError(PDFError):
    """
    Raised when table extraction fails.
    """