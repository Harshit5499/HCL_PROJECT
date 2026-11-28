
import sqlite3
from pathlib import Path

# Find the main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# SQLite database location
DATABASE_PATH = PROJECT_ROOT / "database" / "ipl_database.db"


def get_connection():
    """Create and return a SQLite database connection."""

    DATABASE_PATH.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)

    # Return rows in dictionary-like format
    connection.row_factory = sqlite3.Row

    # Enable foreign key support
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


if __name__ == "__main__":
    connection = get_connection()

    print("SQLite connection successful!")
    print("Database location:", DATABASE_PATH)

    connection.close()
