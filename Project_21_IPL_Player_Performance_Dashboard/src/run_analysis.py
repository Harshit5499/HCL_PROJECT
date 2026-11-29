
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"


def display_results(title, query):

    connection = sqlite3.connect(DATABASE_FILE)

    cursor = connection.cursor()

    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

    cursor.execute(query)

    columns = [item[0] for item in cursor.description]

    print(" | ".join(columns))
    print("-" * 65)

    rows = cursor.fetchall()

    for row in rows:
        print(" | ".join(
            str(value) if value is not None else "NULL"
            for value in row
        ))

    print("\nTotal records:", len(rows))

    connection.close()


# Top 10 batsmen
display_results(
    "TOP 10 IPL BATSMEN",
    """
    SELECT PLAYER, SUM(RUNS) AS TOTAL_RUNS
    FROM IPL_BATTING
    GROUP BY PLAYER
    ORDER BY TOTAL_RUNS DESC
    LIMIT 10
    """
)

# Top 10 bowlers
display_results(
    "TOP 10 IPL BOWLERS",
    """
    SELECT PLAYER, SUM(WICKETS) AS TOTAL_WICKETS
    FROM IPL_BOWLING
    GROUP BY PLAYER
    ORDER BY TOTAL_WICKETS DESC
    LIMIT 10
    """
)

# Season-wise runs
display_results(
    "SEASON-WISE TOTAL RUNS",
    """
    SELECT SEASON, SUM(RUNS) AS TOTAL_RUNS
    FROM IPL_BATTING
    GROUP BY SEASON
    ORDER BY SEASON
    """
)

print("\nIPL SQL ANALYSIS COMPLETED SUCCESSFULLY!")
