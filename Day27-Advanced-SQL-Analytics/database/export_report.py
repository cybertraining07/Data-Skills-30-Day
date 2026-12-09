
import sqlite3
from pathlib import Path

import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "retail_analytics.db"
SQL_PATH = BASE_DIR / "sql" / "advanced_queries.sql"
REPORT_PATH = BASE_DIR / "reports" / "Day27_Advanced_SQL_Analytics_Report.xlsx"


def export_report():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    statements = [
        statement.strip()
        for statement in SQL_PATH.read_text(encoding="utf-8").split(";")
        if statement.strip()
    ]

    sheet_names = [
        "Business Overview",
        "Regional Performance",
        "Category Performance",
        "Monthly Performance",
        "Top Customers",
        "Product Rankings",
        "Regional Rankings",
        "Customer Analytics",
        "Product Profitability",
        "Revenue Trends",
    ]

    with sqlite3.connect(DB_PATH) as connection:
        with pd.ExcelWriter(REPORT_PATH, engine="openpyxl") as writer:
            for statement, sheet_name in zip(statements, sheet_names):
                df = pd.read_sql_query(statement, connection)
                df.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False,
                )

            workbook = writer.book

            for worksheet in workbook.worksheets:
                worksheet.freeze_panes = "A2"
                worksheet.auto_filter.ref = worksheet.dimensions

                for cell in worksheet[1]:
                    cell.font = Font(
                        bold=True,
                        color="FFFFFF",
                    )
                    cell.fill = PatternFill(
                        fill_type="solid",
                        fgColor="1F4E78",
                    )
                    cell.alignment = Alignment(
                        horizontal="center"
                    )

                for column_cells in worksheet.columns:
                    max_length = max(
                        len(str(cell.value or ""))
                        for cell in column_cells
                    )
                    column_letter = get_column_letter(
                        column_cells[0].column
                    )
                    worksheet.column_dimensions[
                        column_letter
                    ].width = min(max_length + 3, 32)

    print("Excel report created successfully.")
    print(f"Report: {REPORT_PATH}")
    print(f"Worksheets: {len(sheet_names)}")


if __name__ == "__main__":
    export_report()
