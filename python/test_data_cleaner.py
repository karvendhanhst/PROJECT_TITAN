from config.data_cleaner import DataCleaner

cleaner = DataCleaner()

tests = [

    "1,250",

    "(1,250)",

    "₹3,550",

    "15%",

    "-",

    "--",

    "N/A",

    "FY25",

    "FY24",

    "2025",

    "31-Mar-2025",

    "2024-25"
]

print("=" * 60)

for t in tests:
    print(f"{t:15} --> {cleaner.to_number(t)}")

print("=" * 60)

years = [

    "FY25",

    "FY24",

    "2025",

    "2024",

    "31-Mar-2025",

    "2024-25"
]

for y in years:
    print(f"{y:15} --> {cleaner.clean_year(y)}")

print("=" * 60)