import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "cafe.db"
SQL_FILE = BASE_DIR / "orders.sql"

# Check that the existing database is present
if not DATABASE.exists():
    print("Database not found. Complete 8.2 first.")
else:
    # Connect to the existing database
    with sqlite3.connect(DATABASE) as connection:
        connection.execute("PRAGMA foreign_keys = ON")

        # Add the related tables and sample records
        connection.executescript(
            SQL_FILE.read_text(encoding="utf-8")
        )

    print("Orders and OrderItems are ready.")