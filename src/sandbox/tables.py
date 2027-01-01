"""Comma-separated table helpers."""


def parse_table(text: str) -> list[dict[str, str]]:
    """Read comma-separated text whose first line names the columns.

    Cells are trimmed and empty lines skipped. A row with a different number
    of cells than the header raises ValueError naming its (1-based) line.
    """
    columns: list[str] | None = None
    rows: list[dict[str, str]] = []
    for number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        cells = [cell.strip() for cell in line.split(",")]
        if columns is None:
            columns = cells
        elif len(cells) != len(columns):
            raise ValueError(f"line {number}: expected {len(columns)} cells, got {len(cells)}")
        else:
            rows.append(dict(zip(columns, cells, strict=True)))
    return rows


def format_table(rows: list[dict[str, str]]) -> str:
    """Give comma-separated text, columns in the order of the first row."""
    if not rows:
        return ""
    columns = list(rows[0])
    lines = [",".join(columns)]
    lines.extend(",".join(row[column] for column in columns) for row in rows)
    return "\n".join(lines)


def sort_table(
    rows: list[dict[str, str]], column: str, descending: bool = False
) -> list[dict[str, str]]:
    """Return a new list sorted by column; KeyError for an unknown column."""
    if rows and any(column not in row for row in rows):
        raise KeyError(column)
    return sorted(rows, key=lambda row: row[column], reverse=descending)
