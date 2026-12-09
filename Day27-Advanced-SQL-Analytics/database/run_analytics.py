
import sqlite3
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "retail_analytics.db"
SQL_PATH = BASE_DIR / "sql" / "advanced_queries.sql"


def run_analytics():
    if not DB_PATH.exists():
        raise FileNotFoundError(f"Database not found: {DB_PATH}")

    if not SQL_PATH.exists():
        raise FileNotFoundError(f"SQL file not found: {SQL_PATH}")

    sql_text = SQL_PATH.read_text(encoding="utf-8")

    # Split the SQL file into individual statements.
    statements = [
        statement.strip()
        for statement in sql_text.split(";")
        if statement.strip()
    ]

    with sqlite3.connect(DB_PATH) as connection:
        for index, statement in enumerate(statements, start=1):
            result = pd.read_sql_query(statement, connection)

            print("\n" + "=" * 65)
            print(f"QUERY {index}")
            print("=" * 65)
            print(result.to_string(index=False))

    print("\nAll SQL analytics queries executed successfully.")
    print(f"Total queries executed: {len(statements)}")


if __name__ == "__main__":
    run_analytics()
