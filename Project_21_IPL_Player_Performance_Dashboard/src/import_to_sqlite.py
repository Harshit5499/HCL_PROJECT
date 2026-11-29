
import sqlite3
from pathlib import Path
import pandas as pd

# Main project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset paths
MATCHES_FILE = PROJECT_ROOT / "data" / "raw" / "matches.csv"
DELIVERIES_FILE = PROJECT_ROOT / "data" / "raw" / "deliveries.csv"

# SQLite database path
DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"


def import_csv_to_sqlite():

    print("Starting IPL dataset import...")

    # Check whether the CSV files exist
    if not MATCHES_FILE.exists():
        raise FileNotFoundError(f"Missing file: {MATCHES_FILE}")

    if not DELIVERIES_FILE.exists():
        raise FileNotFoundError(f"Missing file: {DELIVERIES_FILE}")

    # Read CSV files
    print("Reading matches.csv...")
    matches = pd.read_csv(MATCHES_FILE, low_memory=False)

    print("Reading deliveries.csv...")
    deliveries = pd.read_csv(DELIVERIES_FILE, low_memory=False)

    print("Connecting to SQLite database...")

    connection = sqlite3.connect(DATABASE_FILE)

    try:
        # Import matches
        matches.to_sql(
            "MATCHES_RAW",
            connection,
            if_exists="replace",
            index=False,
            chunksize=5000
        )

        print(f"Matches imported: {len(matches):,} records")

        # Import deliveries
        deliveries.to_sql(
            "DELIVERIES_RAW",
            connection,
            if_exists="replace",
            index=False,
            chunksize=10000
        )

        print(f"Deliveries imported: {len(deliveries):,} records")

        # Create indexes for faster SQL queries
        match_columns = matches.columns.tolist()
        delivery_columns = deliveries.columns.tolist()

        if "id" in match_columns:
            connection.execute(
                'CREATE INDEX IF NOT EXISTS idx_matches_id ON MATCHES_RAW ("id")'
            )
        elif "match_id" in match_columns:
            connection.execute(
                'CREATE INDEX IF NOT EXISTS idx_matches_id ON MATCHES_RAW ("match_id")'
            )

        if "match_id" in delivery_columns:
            connection.execute(
                'CREATE INDEX IF NOT EXISTS idx_deliveries_match ON DELIVERIES_RAW ("match_id")'
            )

        connection.commit()

        print("\nIPL data imported successfully!")
        print("Database:", DATABASE_FILE)

    finally:
        connection.close()


if __name__ == "__main__":
    import_csv_to_sqlite()
