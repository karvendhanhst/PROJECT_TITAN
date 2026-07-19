from config.unit_detector import UnitDetector

detector = UnitDetector()

tests = [

    "₹ in Crores",

    "₹ in Lakhs",

    "₹ in Millions",

    "₹ in Billions",

    "₹ in Thousands",

    "₹"

]

print("=" * 70)

for t in tests:

    unit = detector.detect(t)

    print(f"{t:25} --> {unit}")

print("=" * 70)

value = 250

for unit in [

    "RUPEE",

    "THOUSAND",

    "LAKH",

    "MILLION",

    "CRORE",

    "BILLION"

]:

    print(f"{unit:12} {value} --> {detector.convert(value, unit):,.0f}")

print("=" * 70)