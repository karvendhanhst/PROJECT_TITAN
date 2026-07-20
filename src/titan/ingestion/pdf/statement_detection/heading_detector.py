"""
Statement heading detector.
"""


class HeadingDetector:
    """Detects financial statement headings."""

    def detect(self, text: str):
        if not text or not text.strip():
            return None

        return text.strip()