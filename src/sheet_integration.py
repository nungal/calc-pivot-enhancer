
"""Integrate calculated fields with LibreOffice Calc."""

from .uno_bridge import connect_to_libreoffice
from .calculated_field import calculate_field


def create_demo_sheet(desktop):
    """Create a spreadsheet with sample sales data."""

    document = desktop.loadComponentFromURL(
        "private:factory/scalc",
        "_blank",
        0,
        ()
    )

    sheet = document.Sheets.getByIndex(0)

    data = (
        ("Manager", "Net", "Total Cost"),
        ("Smith", 1500, 900),
        ("Smith", 2200, 1400),
        ("Jones", 1800, 1100),
        ("Jones", 3000, 1900),
        ("Brown", 2500, 1600)
    )

    sheet.getCellRangeByName("A1:C6").setDataArray(data)

    return document, sheet


def add_calculated_field(sheet, name, formula):
    """Add a calculated column to the spreadsheet."""

    cursor = sheet.createCursor()
    cursor.gotoEndOfUsedArea(False)

    address = cursor.getRangeAddress()

    last_row = address.EndRow
    last_column = address.EndColumn

    data = sheet.getCellRangeByPosition(
        0, 0, last_column, last_row
    ).getDataArray()

    headers = data[0]

    if not name.strip():
        raise ValueError("Empty field name.")

    if name in headers:
        raise ValueError("Field already exists.")

    if any(not isinstance(h, str) or not h.strip()
           for h in headers):
        raise ValueError("Invalid column heading.")

    if len(headers) != len(set(headers)):
        raise ValueError("Duplicate column headings.")

    results = []

    for record in data[1:]:
        fields = dict(zip(headers, record))
        result = calculate_field(formula, fields)
        results.append((result,))

    new_column = last_column + 1

    sheet.getCellByPosition(new_column, 0).String = name

    if results:
        sheet.getCellRangeByPosition(
            new_column, 1,
            new_column, last_row
        ).setDataArray(tuple(results))

    return len(results)


if __name__ == "__main__":

    desktop = connect_to_libreoffice()

    document, sheet = create_demo_sheet(desktop)

    records = add_calculated_field(
        sheet,
        "Gross",
        "= Net - Total Cost"
    )

    print("Calc Pivot Enhancer")
    print("-------------------")
    print("Calculated field: Gross")
    print("Formula: Net - Total Cost")
    print(f"Records processed: {records}")
    print("SUCCESS: Calculated field created.")
