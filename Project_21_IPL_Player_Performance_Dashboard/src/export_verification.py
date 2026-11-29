
import sqlite3
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "database" / "ipl_database.db"
OUTPUT = ROOT / "docs" / "player_verification.csv"

players = [
    "V Kohli",
    "RG Sharma",
    "MS Dhoni",
    "DA Warner",
    "AB de Villiers"
]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

results = []

for player in players:
    cursor.execute("""
        SELECT
            PLAYER,
            SUM(RUNS),
            SUM(BALLS_FACED),
            SUM(DISMISSALS),
            SUM(FOURS),
            SUM(SIXES)
        FROM IPL_BATTING
        WHERE LOWER(PLAYER) = LOWER(?)
        GROUP BY PLAYER
    """, (player,))

    row = cursor.fetchone()

    if row:
        name, runs, balls, dismissals, fours, sixes = row

        average = runs / dismissals if dismissals else None
        strike_rate = (runs * 100 / balls) if balls else None

        results.append([
            name, runs, balls, dismissals,
            fours, sixes, average, strike_rate
        ])
    else:
        print("Player not found:", player)

connection.close()

with open(OUTPUT, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "PLAYER", "RUNS", "BALLS_FACED", "DISMISSALS",
        "FOURS", "SIXES", "BATTING_AVERAGE", "STRIKE_RATE"
    ])

    writer.writerows(results)

print("\nPLAYER VERIFICATION DATA EXPORTED")
print("File:", OUTPUT)
print("Players exported:", len(results))

for row in results:
    print(row)
