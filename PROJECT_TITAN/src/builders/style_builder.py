"""
============================================================
PROJECT TITAN
Module : Style Builder
Version : 1.0
Purpose : Create reusable Excel styles
============================================================
"""

from openpyxl.styles import Font, PatternFill, Border, Side, Alignment


class StyleBuilder:

    def __init__(self):

        thin = Side(border_style="thin", color="D9D9D9")

        # --------------------------------------------------
        # Fonts
        # --------------------------------------------------

        self.title_font = Font(
            name="Arial",
            size=14,
            bold=True,
            color="FFFFFF"
        )

        self.header_font = Font(
            name="Arial",
            size=11,
            bold=True,
            color="FFFFFF"
        )

        self.normal_font = Font(
            name="Arial",
            size=10
        )

        self.output_font = Font(
            name="Arial",
            size=10,
            bold=True
        )

        # --------------------------------------------------
        # Colors
        # --------------------------------------------------

        self.title_fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        self.header_fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        self.input_fill = PatternFill(
            fill_type="solid",
            fgColor="D9EAF7"
        )

        self.output_fill = PatternFill(
            fill_type="solid",
            fgColor="E2F0D9"
        )

        self.warning_fill = PatternFill(
            fill_type="solid",
            fgColor="FFF2CC"
        )

        self.error_fill = PatternFill(
            fill_type="solid",
            fgColor="F8CBAD"
        )

        # --------------------------------------------------
        # Borders
        # --------------------------------------------------

        self.border = Border(
            left=thin,
            right=thin,
            top=thin,
            bottom=thin
        )

        # --------------------------------------------------
        # Alignment
        # --------------------------------------------------

        self.center = Alignment(
            horizontal="center",
            vertical="center"
        )

        self.left = Alignment(
            horizontal="left",
            vertical="center"
        )

        self.right = Alignment(
            horizontal="right",
            vertical="center"
        )