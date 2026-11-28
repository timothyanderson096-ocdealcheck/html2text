import pytest

from html2text import HTML2Text


@pytest.mark.parametrize(
    "first, second, expected",
    [
        ("<td></td><td>East</td>", "<td>West</td><td>South</td>", "| | East|"),
        ("<td></td>", "<td>South</td>", "| |"),
    ],
)
def test_empty_first_data_cell_keeps_its_column(first, second, expected):
    html = "<table><tr>" + first + "</tr><tr>" + second + "</tr></table>"
    rows = HTML2Text(bodywidth=0).handle(html).splitlines()
    assert len(rows) == 4
    assert rows[2].rstrip() == expected
