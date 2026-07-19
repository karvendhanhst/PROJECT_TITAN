from titan.extraction.table_cleaner import TableCleaner
from titan.models.table.financial_cell import FinancialCell
from titan.models.table.financial_row import FinancialRow
from titan.models.table.financial_table import FinancialTable


def make_table(*rows: tuple[str, ...]) -> FinancialTable:

    financial_rows = []

    for row_index, values in enumerate(rows):

        cells = tuple(
            FinancialCell(
                value=value,
                row=row_index,
                column=column,
            )
            for column, value in enumerate(values)
        )

        financial_rows.append(FinancialRow(cells=cells))

    return FinancialTable(
        page_number=1,
        rows=tuple(financial_rows),
    )


def test_trim_whitespace():

    table = make_table(
        ("   Revenue   ", " 100 "),
    )

    cleaned = TableCleaner().clean(table)

    assert cleaned.rows[0].cells[0].value == "Revenue"
    assert cleaned.rows[0].cells[1].value == "100"


def test_remove_note_reference():

    table = make_table(
        ("Revenue (Note 4)", "100"),
    )

    cleaned = TableCleaner().clean(table)

    assert cleaned.rows[0].cells[0].value == "Revenue"


def test_collapse_spaces():

    table = make_table(
        ("Revenue      From      Operations",),
    )

    cleaned = TableCleaner().clean(table)

    assert (
        cleaned.rows[0].cells[0].value
        == "Revenue From Operations"
    )


def test_remove_empty_row():

    table = make_table(
        ("Revenue", "100"),
        ("", ""),
    )

    cleaned = TableCleaner().clean(table)

    assert len(cleaned.rows) == 1


def test_original_table_is_unchanged():

    table = make_table(
        (" Revenue ",),
    )

    TableCleaner().clean(table)

    assert table.rows[0].cells[0].value == " Revenue "