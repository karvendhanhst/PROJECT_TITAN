class UnitDetector:

    def __init__(self):
        pass

    def detect(self, text):

        text = str(text).lower()

        if "crore" in text or "crores" in text:
            return "CRORE"

        if "lakh" in text or "lakhs" in text:
            return "LAKH"

        if "million" in text or "millions" in text:
            return "MILLION"

        if "billion" in text or "billions" in text:
            return "BILLION"

        if "thousand" in text or "thousands" in text:
            return "THOUSAND"

        return "RUPEE"

    def multiplier(self, unit):

        multipliers = {

            "RUPEE": 1,

            "THOUSAND": 1_000,

            "LAKH": 100_000,

            "MILLION": 1_000_000,

            "CRORE": 10_000_000,

            "BILLION": 1_000_000_000

        }

        return multipliers.get(unit, 1)

    def convert(self, value, unit):

        if value is None:
            return None

        return value * self.multiplier(unit)