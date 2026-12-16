
"""Create PivotTables using the LibreOffice DataPilot API."""

import uno

from .uno_bridge import connect_to_libreoffice
from .sheet_integration import (
    create_demo_sheet,
    add_calculated_field
)


def create_pivot_table(document, source_sheet):

    source_range = source_sheet.getCellRangeByName(
        "A1:D6"
    )

    source_address = source_range.getRangeAddress()

    document.Sheets.insertNewByName(
        "Pivot Summary",
        document.Sheets.getCount()
    )

    pivot_sheet = document.Sheets.getByName(
        "Pivot Summary"
    )

    tables = pivot_sheet.getDataPilotTables()

    descriptor = tables.createDataPilotDescriptor()

    descriptor.setSourceRange(source_address)

    fields = descriptor.getDataPilotFields()

    row_orientation = uno.Enum(
        "com.sun.star.sheet.DataPilotFieldOrientation",
        "ROW"
    )

    data_orientation = uno.Enum(
        "com.sun.star.sheet.DataPilotFieldOrientation",
        "DATA"
    )

    sum_function = uno.Enum(
        "com.sun.star.sheet.GeneralFunction",
        "SUM"
    )

    manager = fields.getByName("Manager")
    manager.Orientation = row_orientation

    for name in ("Net", "Total Cost", "Gross"):

        field = fields.getByName(name)

        field.Orientation = data_orientation
        field.Function = sum_function
    column_orientation = uno.Enum(
        "com.sun.star.sheet.DataPilotFieldOrientation",
        "COLUMN"
    )

    data_layout = descriptor.getDataLayoutField()
    data_layout.Orientation = column_orientation
    descriptor.RowGrand = True
    descriptor.ColumnGrand = True

    destination = pivot_sheet.getCellRangeByName(
        "A3"
    ).getCellAddress()

    tables.insertNewByName(
        "SalesPivot",
        destination,
        descriptor
    )

    return pivot_sheet


if __name__ == "__main__":

    desktop = connect_to_libreoffice()

    document, sheet = create_demo_sheet(desktop)

    add_calculated_field(
        sheet,
        "Gross",
        "= Net - Total Cost"
    )

    pivot_sheet = create_pivot_table(
        document,
        sheet
    )

    document.getCurrentController().setActiveSheet(
        pivot_sheet
    )

    print("Calc Pivot Enhancer")
    print("-------------------")
    print("PivotTable: SalesPivot")
    print("Row field: Manager")
    print("Data fields: Net, Total Cost, Gross")
    print("Aggregation: SUM")
    print("SUCCESS: PivotTable created.")
