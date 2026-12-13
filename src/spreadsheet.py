

"""Create and manipulate a LibreOffice Calc spreadsheet."""

from uno_bridge import connect_to_libreoffice


def create_spreadsheet():
    """Create a new spreadsheet document."""

    desktop = connect_to_libreoffice()

    document = desktop.loadComponentFromURL(
        "private:factory/scalc",
        "_blank",
        0,
        ()
    )

    sheet = document.Sheets.getByIndex(0)

    # Create column headings
    sheet.getCellRangeByName("A1").String = "Net"
    sheet.getCellRangeByName("B1").String = "Total Cost"
    sheet.getCellRangeByName("C1").String = "Gross"

    # Enter sample sales data
    sheet.getCellRangeByName("A2").Value = 1500
    sheet.getCellRangeByName("B2").Value = 900

    # Calculate Gross
    sheet.getCellRangeByName("C2").Formula = "=A2-B2"

    # Read the calculated result
    gross = sheet.getCellRangeByName("C2").Value

    print(f"Gross: ${gross:,.2f}")


if __name__ == "__main__":
    create_spreadsheet()
