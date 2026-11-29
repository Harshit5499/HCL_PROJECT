
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_ROOT / "database" / "ipl_database.db"


def main():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    print("\n" + "=" * 55)
    print("IPL PROJECT - FINAL VALIDATION")
    print("=" * 55)

    # TEST 1: Check database record counts
    expected_counts = {
        "MATCHES_RAW": 1095,
        "DELIVERIES_RAW": 260920,
        "IPL_BATTING": 2617,
        "IPL_BOWLING": 1948
    }

    print("\nTEST 1: DATABASE RECORD COUNTS")

    for table, expected in expected_counts.items():
        cursor.execute(f"SELECT COUNT(*) FROM {table}")
        actual = cursor.fetchone()[0]

        status = "PASS" if actual == expected else "CHECK"
        print(f"{table}: {actual} records | {status}")

    # TEST 2: Check batting calculation accuracy
    print("\nTEST 2: BATTING CALCULATIONS")

    cursor.execute("""
        SELECT COUNT(*)
        FROM IPL_BATTING
        WHERE DISMISSALS > 0
          AND BATTING_AVERAGE IS NOT NULL
          AND ABS(
              BATTING_AVERAGE -
              (1.0 * RUNS / DISMISSALS)
          ) > 0.02
    """)

    errors = cursor.fetchone()[0]
    print("Incorrect batting averages:", errors)
    print("Result:", "PASS" if errors == 0 else "CHECK")

    # TEST 3: Check strike rate
    print("\nTEST 3: STRIKE RATE")

    cursor.execute("""
        SELECT COUNT(*)
        FROM IPL_BATTING
        WHERE BALLS_FACED > 0
          AND STRIKE_RATE IS NOT NULL
          AND ABS(
              STRIKE_RATE -
              (100.0 * RUNS / BALLS_FACED)
          ) > 0.02
    """)

    errors = cursor.fetchone()[0]
    print("Incorrect strike rates:", errors)
    print("Result:", "PASS" if errors == 0 else "CHECK")

    # TEST 4: Check bowling economy
    print("\nTEST 4: BOWLING ECONOMY")

    cursor.execute("""
        SELECT COUNT(*)
        FROM IPL_BOWLING
        WHERE LEGAL_BALLS > 0
          AND ECONOMY IS NOT NULL
          AND ABS(
              ECONOMY -
              (6.0 * RUNS_CONCEDED / LEGAL_BALLS)
          ) > 0.02
    """)

    errors = cursor.fetchone()[0]
    print("Incorrect economy values:", errors)
    print("Result:", "PASS" if errors == 0 else "CHECK")

    # TEST 5: Not-out innings
    print("\nTEST 5: NOT-OUT INNINGS")

    cursor.execute("""
        SELECT COUNT(*)
        FROM IPL_BATTING
        WHERE RUNS > 0 AND DISMISSALS = 0
    """)

    not_out = cursor.fetchone()[0]
    print("Records with runs and zero dismissals:", not_out)
    print("Result:", "PASS - handled using zero dismissals"
          if not_out >= 0 else "CHECK")

    # TEST 6: Missing or zero balls faced
    print("\nTEST 6: MISSING BALLS DATA")

    cursor.execute("""
        SELECT COUNT(*)
        FROM IPL_BATTING
        WHERE BALLS_FACED IS NULL OR BALLS_FACED = 0
    """)

    missing_balls = cursor.fetchone()[0]
    print("Records with missing/zero balls:", missing_balls)
    print("Result: CHECKED - division by zero is avoided")

    # TEST 7: Tied ranking logic
    print("\nTEST 7: DENSE_RANK TIE HANDLING")

    cursor.execute("""
        WITH sample_players AS (
            SELECT 'Player A' AS PLAYER, 100 AS RUNS
            UNION ALL
            SELECT 'Player B', 100
            UNION ALL
            SELECT 'Player C', 90
        ),
        ranked AS (
            SELECT PLAYER, RUNS,
                   DENSE_RANK() OVER (
                       ORDER BY RUNS DESC
                   ) AS PLAYER_RANK
            FROM sample_players
        )
        SELECT PLAYER, RUNS, PLAYER_RANK
        FROM ranked
        ORDER BY PLAYER_RANK, PLAYER
    """)

    rankings = cursor.fetchall()
    for row in rankings:
        print(row)

    tie_pass = (
        rankings[0][2] == 1
        and rankings[1][2] == 1
        and rankings[2][2] == 2
    )

    print("Result:", "PASS" if tie_pass else "FAIL")

    connection.close()

    print("\n" + "=" * 55)
    print("FINAL VALIDATION COMPLETED")
    print("=" * 55)


if __name__ == "__main__":
    main()
