"""
===========================================================
Project Titan - Text Cleaner
===========================================================

Normalize extracted PDF text.

Responsibilities
----------------
- Normalize line endings
- Remove trailing whitespace
- Collapse repeated spaces
- Preserve table structure
===========================================================
"""

from __future__ import annotations

import re


class TextCleaner:
    """
    Clean extracted PDF text while preserving layout.
    """

    _MULTIPLE_SPACES = re.compile(r"[ ]{2,}")

    def clean(self, text: str) -> str:
        """
        Clean extracted page text.
        """

        if not text:
            return ""

        # Normalize line endings
        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        # Remove trailing whitespace
        text = "\n".join(line.rstrip() for line in text.splitlines())

        # Collapse repeated spaces (but not tabs)
        text = self._MULTIPLE_SPACES.sub(" ", text)

        return text.strip()