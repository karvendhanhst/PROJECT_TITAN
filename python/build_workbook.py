from pathlib import Path

from src1.builders.workbook_builder import WorkbookBuilder


PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_FILE = PROJECT_ROOT / "excel" / "Project_Titan.xlsx"


def main():

    builder = WorkbookBuilder()

    builder.create_workbook()

    builder.save(OUTPUT_FILE)


if __name__ == "__main__":
    main()