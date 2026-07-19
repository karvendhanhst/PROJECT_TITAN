from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment

class ExcelWriter:

    def __init__(self):
        self.wb = Workbook()

        # Remove default sheet
        self.wb.remove(self.wb.active)

    # -------------------------------------------------------
    # Styling
    # -------------------------------------------------------

    def header(self, cell):
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill("solid", fgColor="1F4E78")
        cell.alignment = Alignment(horizontal="center")

    def section(self, cell):
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor="D9EAD3")

    # -------------------------------------------------------
    # Assumptions
    # -------------------------------------------------------

    def add_assumptions(self, assumptions):

        ws = self.wb.create_sheet("Assumptions")

        ws["A1"] = "PROJECT TITAN"
        self.header(ws["A1"])

        ws["A3"] = "Assumption"
        ws["B3"] = "Value"

        self.header(ws["A3"])
        self.header(ws["B3"])

        row = 4

        for key, value in assumptions.items():

            ws.cell(row=row, column=1).value = key
            ws.cell(row=row, column=2).value = value

            row += 1

    # -------------------------------------------------------
    # Forecast
    # -------------------------------------------------------

    def add_forecast(self, forecast):

        ws = self.wb.create_sheet("Forecast")

        headers = [
            "Year",
            "Revenue",
            "Growth %",
            "EBIT",
            "NOPAT",
            "Depreciation",
            "Capex",
            "Change WC",
            "FCF"
        ]

        for col, h in enumerate(headers, start=1):

            cell = ws.cell(row=1, column=col)
            cell.value = h
            self.header(cell)

        row = 2

        for y in forecast:

            ws.cell(row=row, column=1).value = y.year
            ws.cell(row=row, column=2).value = y.revenue
            ws.cell(row=row, column=3).value = y.growth
            ws.cell(row=row, column=4).value = y.ebit
            ws.cell(row=row, column=5).value = y.nopat
            ws.cell(row=row, column=6).value = y.depreciation
            ws.cell(row=row, column=7).value = y.capex
            ws.cell(row=row, column=8).value = y.change_wc
            ws.cell(row=row, column=9).value = y.free_cash_flow

            row += 1

    # -------------------------------------------------------
    # DCF
    # -------------------------------------------------------

    def add_dcf(self, dcf):

        ws = self.wb.create_sheet("DCF")

        ws["A1"] = "Metric"
        ws["B1"] = "Value"

        self.header(ws["A1"])
        self.header(ws["B1"])

        values = {

            "PV FCF": dcf.pv_fcf,
            "PV Terminal": dcf.pv_terminal,
            "Terminal Value": dcf.terminal_value,
            "Enterprise Value": dcf.enterprise_value,
            "Equity Value": dcf.equity_value,
            "Intrinsic Value": dcf.intrinsic_value

        }

        row = 2

        for k, v in values.items():

            ws.cell(row=row, column=1).value = k
            ws.cell(row=row, column=2).value = v

            row += 1

    # -------------------------------------------------------
    # Save
    # -------------------------------------------------------

    def save(self, filename):

        self.wb.save(filename)