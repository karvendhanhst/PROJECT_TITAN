"""
============================================================
PROJECT TITAN
Financial Statement Detection Engine
============================================================
"""

import pdfplumber  # type: ignore


SEARCH_PATTERNS = {

    "Balance Sheet": [
        "balance sheet",
        "consolidated balance sheet",
        "standalone balance sheet",
        "statement of financial position",
    ],

    "Profit & Loss": [
        "statement of profit and loss",
        "profit and loss",
        "statement of profit & loss",
        "statement of operations",
        "income statement",
    ],

    "Cash Flow": [
        "statement of cash flows",
        "cash flow statement",
        "statement of cash flow",
        "cash flows",
    ],

    "Notes": [
        "notes forming part",
        "notes to financial statements",
        "notes to accounts",
    ]

}


def find_financial_statement_pages(pdf_path):

    found_pages = {}

    print("\nScanning PDF...\n")

    with pdfplumber.open(pdf_path) as pdf:

        total_pages = len(pdf.pages)

        for page_no, page in enumerate(pdf.pages, start=1):

            text = page.extract_text()

            if text is None:
                continue

            text = text.lower()

            for statement, patterns in SEARCH_PATTERNS.items():

                if statement in found_pages:
                    continue

                for pattern in patterns:

                    if pattern in text:

                        found_pages[statement] = page_no

                        print(f"✓ {statement:<20} Page {page_no}")

                        break

    print("\nScan Complete.")

    print(f"Pages Scanned : {total_pages}")

    return found_pages