import re


class DataCleaner:

    def __init__(self):
        pass

    # -------------------------------
    # Convert string to number
    # -------------------------------
    def to_number(self, value):

        if value is None:
            return None

        if isinstance(value, (int, float)):
            return float(value)

        value = str(value).strip()

        if value == "":
            return None

        # Missing values
        if value.lower() in [
            "-",
            "--",
            "---",
            "na",
            "n/a",
            "nil",
            "none"
        ]:
            return None

        # Remove commas

        value = value.replace(",", "")

        # Negative numbers

        if value.startswith("(") and value.endswith(")"):
            value = "-" + value[1:-1]

        # Remove ₹

        value = value.replace("₹", "")

        # Remove %

        value = value.replace("%", "")

        # Remove spaces

        value = value.strip()

        try:
            return float(value)
        except:
            return None

    # -------------------------------
    # Detect financial year
    # -------------------------------
    def clean_year(self, year):

        year = str(year)

        year = year.strip()

        year = year.replace(" ", "")

        year = year.replace("-", "")

        year = year.replace("/", "")

        year = year.upper()

        if "2025" in year:
            return "FY2025"

        if "2024" in year:
            return "FY2024"

        if "2023" in year:
            return "FY2023"

        if "2022" in year:
            return "FY2022"

        if "2021" in year:
            return "FY2021"

        if "FY25" in year:
            return "FY2025"

        if "FY24" in year:
            return "FY2024"

        if "FY23" in year:
            return "FY2023"

        return year