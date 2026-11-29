
import sqlite3
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"
OUTPUT_FOLDER = PROJECT_ROOT / "data" / "clean"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)


def export_powerbi_data():

    print("Starting Power BI data export...")

    connection = sqlite3.connect(DATABASE_FILE)

    try:
        # Export batting statistics
        batting = pd.read_sql_query(
            "SELECT * FROM IPL_BATTING",
            connection
        )

        batting_file = OUTPUT_FOLDER / "batting_player_season.csv"
        batting.to_csv(batting_file, index=False)

        print("Batting data exported:", len(batting), "records")

        # Export bowling statistics
        bowling = pd.read_sql_query(
            "SELECT * FROM IPL_BOWLING",
            connection
        )

        bowling_file = OUTPUT_FOLDER / "bowling_player_season.csv"
        bowling.to_csv(bowling_file, index=False)

        print("Bowling data exported:", len(bowling), "records")

        # Export match information
        matches = pd.read_sql_query(
            "SELECT * FROM MATCHES_RAW",
            connection
        )

        matches_file = OUTPUT_FOLDER / "matches_clean.csv"
        matches.to_csv(matches_file, index=False)

        print("Match data exported:", len(matches), "records")

        print("\nPower BI data export completed successfully!")

    finally:
        connection.close()


if __name__ == "__main__":
    export_powerbi_data()
