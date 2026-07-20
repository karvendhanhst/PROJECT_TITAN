"""
===========================================================
Project Titan

Analysis Result Model

Standard output object returned by Titan.analyze()

Author : Project Titan
Version : 1.0.0
===========================================================
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime
from typing import Any, Dict, Optional


@dataclass(slots=True)
class AnalysisResult:
    """
    Final output returned by Project Titan.

    This object stores every output generated during
    the complete analysis pipeline.

    Future versions will replace 'Any' with strongly
    typed models such as:

    - HistoricalAnalysis
    - ForecastResult
    - ValuationResult
    - RelativeValuation
    - SensitivityResult
    - FootballField
    """

    # --------------------------------------------------
    # Company Information
    # --------------------------------------------------

    company_name: str
    ticker: str

    analysis_date: datetime = field(default_factory=datetime.now)

    # --------------------------------------------------
    # Analysis
    # --------------------------------------------------

    historical: Optional[Any] = None
    forecast: Optional[Any] = None

    # --------------------------------------------------
    # Valuation
    # --------------------------------------------------

    valuation: Optional[Any] = None
    relative: Optional[Any] = None
    sensitivity: Optional[Any] = None
    football_field: Optional[Any] = None

    # --------------------------------------------------
    # Charts
    # --------------------------------------------------

    charts: Dict[str, Any] = field(default_factory=dict)

    # --------------------------------------------------
    # Reports
    # --------------------------------------------------

    report: Optional[Any] = None

    # --------------------------------------------------
    # Additional Information
    # --------------------------------------------------

    metadata: Dict[str, Any] = field(default_factory=dict)

    # ==================================================
    # Summary
    # ==================================================

    def summary(self) -> Dict[str, Any]:
        """
        Returns a lightweight summary of the analysis.
        """

        intrinsic_value = None

        if self.valuation is not None:
            intrinsic_value = getattr(
                self.valuation,
                "intrinsic_value",
                None
            )

        return {
            "company": self.company_name,
            "ticker": self.ticker,
            "analysis_date": self.analysis_date,
            "intrinsic_value": intrinsic_value,
        }

    # ==================================================
    # Dictionary Export
    # ==================================================

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert the complete analysis into a dictionary.
        """

        return asdict(self)

    # ==================================================
    # JSON Export
    # ==================================================

    def to_json(self) -> str:
        """
        Convert the complete analysis into JSON.
        """

        return json.dumps(
            asdict(self),
            default=str,
            indent=4
        )

    # ==================================================
    # Metadata
    # ==================================================

    def add_metadata(
        self,
        key: str,
        value: Any
    ) -> None:
        """
        Add metadata to the analysis.
        """

        self.metadata[key] = value

    # ==================================================
    # Chart Registration
    # ==================================================

    def add_chart(
        self,
        name: str,
        chart: Any
    ) -> None:
        """
        Register a chart generated during analysis.
        """

        self.charts[name] = chart

    # ==================================================
    # Placeholders
    # ==================================================

    def to_excel(self, filepath: str) -> None:
        """
        Export analysis to Excel.

        Will be implemented in Sprint 3.
        """

        raise NotImplementedError(
            "Excel export will be implemented in Sprint 3."
        )

    def to_pdf(self, filepath: str) -> None:
        """
        Export analysis to PDF.

        Will be implemented in Sprint 4.
        """

        raise NotImplementedError(
            "PDF export will be implemented in Sprint 4."
        )

    # ==================================================
    # String Representation
    # ==================================================

    def __repr__(self) -> str:
        """
        Developer-friendly representation.
        """

        return (
            f"<AnalysisResult("
            f"company='{self.company_name}', "
            f"ticker='{self.ticker}')>"
        )