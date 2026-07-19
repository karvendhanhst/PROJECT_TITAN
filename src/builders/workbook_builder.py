"""
============================================================
PROJECT TITAN
Workbook Builder
Version : 1.0
============================================================
"""

from pathlib import Path

from openpyxl import Workbook

from src1.builders.sheet_builder import SHEETS
from src1.builders.style_builder import StyleBuilder


class WorkbookBuilder:
    """
    Creates the Project Titan Excel workbook.
    """

    def __init__(self):
        self.wb = Workbook()
        self.styles = StyleBuilder()

    # ---------------------------------------------------------

    def create_workbook(self):
        """
        Create all worksheets.
        """

        # Remove default worksheet
        default_sheet = self.wb.active
        self.wb.remove(default_sheet)

        # Create all required sheets
        for sheet_name in SHEETS:

            ws = self.wb.create_sheet(title=sheet_name)

            self._format_sheet(ws)

        return self.wb

    # ---------------------------------------------------------

    def _format_sheet(self, ws):
        """
        Apply default formatting to a worksheet.
        """

        # Zoom
        ws.sheet_view.zoomScale = 90

        # Freeze first row
        ws.freeze_panes = "A2"

        # Show gridlines
        ws.sheet_view.showGridLines = True

        # Default column widths
        for col in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            ws.column_dimensions[col].width = 18

        # Title
        ws["A1"] = ws.title

        ws["A1"].font = self.styles.title_font
        ws["A1"].fill = self.styles.title_fill
        ws["A1"].alignment = self.styles.center
        ws["A1"].border = self.styles.border

    # ---------------------------------------------------------

    def save(self, file_path):
        """
        Save workbook.
        """

        file_path = Path(file_path)

        file_path.parent.mkdir(parents=True, exist_ok=True)

        self.wb.save(file_path)

        print("=" * 60)
        print("PROJECT TITAN")
        print("Workbook Created Successfully")
        print("=" * 60)
        print(file_path)