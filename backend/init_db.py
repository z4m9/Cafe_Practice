import sqlite3
from pathlib import Path

# Locate the database and SQL files
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "cafe.db"
SCHEMA = BASE_DIR / "schema.sql"

# Avoid overwriting an existing database
if DATABASE.exists():
    print("cafe.db already exists. Back it up before creating a new one.")
else:
    # Create the database and run the SQL
    with sqlite3.connect(DATABASE) as connection:
        connection.executescript(
            SCHEMA.read_text(encoding="utf-8")
        )

    print("Database created successfully.")