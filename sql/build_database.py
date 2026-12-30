"""Build the local SQLite database from the source workbook."""

from pathlib import Path
import sys
import sqlite3

SQL_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SQL_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.data_loader import load_sales_dataset


DATABASE_PATH = SQL_DIR / "sales_analysis.sqlite"
SCHEMA_PATH = SQL_DIR / "schema.sql"


def build_database() -> int:
    """Rebuild sales_records and return the number of imported source rows."""
    sales = load_sales_dataset()
    database_columns = [
        "Order_ID",
        "Order_Date",
        "Customer_ID",
        "Age",
        "Gender",
        "City",
        "Product",
        "Category",
        "Quantity",
        "Unit_Price",
        "Total_Sales",
    ]
    sales_for_sql = sales[database_columns].copy()
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    SQL_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.executescript(schema)
        connection.execute("DELETE FROM sales_records")
        sales_for_sql.to_sql(
            "sales_records", connection, if_exists="append", index=False
        )
        imported_rows = connection.execute(
            "SELECT COUNT(*) FROM sales_records"
        ).fetchone()[0]

    if imported_rows != len(sales):
        raise RuntimeError(
            f"Imported {imported_rows} rows, expected {len(sales)}."
        )

    print(f"Built {DATABASE_PATH.relative_to(PROJECT_ROOT)} with {imported_rows:,} rows.")
    print("Customer_Name is intentionally excluded; no business query needs it.")
    return imported_rows


if __name__ == "__main__":
    build_database()
