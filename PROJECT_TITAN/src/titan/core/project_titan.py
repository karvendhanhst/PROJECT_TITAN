from pathlib import Path


class ProjectTitan:

    def __init__(self):

        self.project_root = Path(__file__).resolve().parents[2]

        self.report_path = None
        self.raw_text = None
        self.statement_pages = None

        self.income = None
        self.balance = None
        self.cashflow = None

        self.ratios = None
        self.forecast = None
        self.dcf = None

        self.output_file = None

    # ------------------------------------------------

    def log(self, message):

        print(f"[Project Titan] {message}")

    # ------------------------------------------------

    def load_pdf(self):

        self.log("Loading Annual Report...")

    # ------------------------------------------------

    def parse_pdf(self):

        self.log("Parsing PDF...")

    # ------------------------------------------------

    def map_financials(self):

        self.log("Mapping Financial Statements...")

    # ------------------------------------------------

    def process_statements(self):

        self.log("Processing Statements...")

    # ------------------------------------------------

    def calculate_ratios(self):

        self.log("Calculating Ratios...")

    # ------------------------------------------------

    def build_forecast(self):

        self.log("Building Forecast...")

    # ------------------------------------------------

    def run_dcf(self):

        self.log("Running DCF...")

    # ------------------------------------------------

    def build_excel(self):

        self.log("Generating Excel Workbook...")

    # ------------------------------------------------

    def finish(self):

        self.log("Completed Successfully.")

    # ------------------------------------------------

    def run(self):

        self.load_pdf()

        self.parse_pdf()

        self.map_financials()

        self.process_statements()

        self.calculate_ratios()

        self.build_forecast()

        self.run_dcf()

        self.build_excel()

        self.finish()