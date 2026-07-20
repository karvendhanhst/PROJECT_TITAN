from titan.ingestion.cell import Cell


def test_cell_creation() -> None:
    cell = Cell(
        row=1,
        column=2,
        text="Revenue",
    )

    assert cell.row == 1
    assert cell.column == 2
    assert cell.text == "Revenue"
    assert not cell.is_empty


def test_empty_cell() -> None:
    cell = Cell(
        row=0,
        column=0,
        text="   ",
    )

    assert cell.is_empty