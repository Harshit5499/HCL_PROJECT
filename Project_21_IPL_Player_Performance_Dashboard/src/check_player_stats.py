
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"

connection = sqlite3.connect(DATABASE_FILE)

for table in ["IPL_BATTING", "IPL_BOWLING"]:

    print("\n==========", table, "==========")

    cursor = connection.execute(
        f"SELECT * FROM {table} LIMIT 5"
    )

    columns = [description[0] for description in cursor.description]

    print("Columns:", columns)

    for row in cursor.fetchall():
        print(row)

connection.close()
