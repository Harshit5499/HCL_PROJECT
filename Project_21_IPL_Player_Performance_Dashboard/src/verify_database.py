
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"

connection = sqlite3.connect(DATABASE_FILE)
cursor = connection.cursor()

tables = ["MATCHES_RAW", "DELIVERIES_RAW"]

for table in tables:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    count = cursor.fetchone()[0]

    print(f"\nTable: {table}")
    print(f"Total records: {count:,}")

    cursor.execute(f"PRAGMA table_info({table})")
    columns = cursor.fetchall()

    print("Columns:")
    for column in columns:
        print("-", column[1])

connection.close()
