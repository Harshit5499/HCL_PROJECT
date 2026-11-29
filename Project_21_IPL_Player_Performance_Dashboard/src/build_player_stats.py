
import sqlite3
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATABASE_FILE = PROJECT_ROOT / "database" / "ipl_database.db"


def build_player_statistics():

    print("Starting player statistics generation...")

    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()

    try:
        # =====================================
        # 1. BATTING STATISTICS
        # =====================================

        print("\nCalculating batting statistics...")

        cursor.execute("DROP TABLE IF EXISTS IPL_BATTING")

        cursor.execute("""
            CREATE TABLE IPL_BATTING AS
            SELECT
                m.season AS SEASON,
                d.batter AS PLAYER,

                SUM(d.batsman_runs) AS RUNS,

                SUM(
                    CASE
                        WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                             NOT IN ('wides', 'wide')
                        THEN 1
                        ELSE 0
                    END
                ) AS BALLS_FACED,

                SUM(
                    CASE
                        WHEN LOWER(TRIM(COALESCE(d.player_dismissed, '')))
                             = LOWER(TRIM(d.batter))
                         AND LOWER(TRIM(COALESCE(d.dismissal_kind, '')))
                             != 'retired hurt'
                        THEN 1
                        ELSE 0
                    END
                ) AS DISMISSALS,

                COUNT(DISTINCT
                    CAST(d.match_id AS TEXT) || '-' ||
                    CAST(d.inning AS TEXT)
                ) AS INNINGS,

                SUM(
                    CASE WHEN d.batsman_runs = 4 THEN 1 ELSE 0 END
                ) AS FOURS,

                SUM(
                    CASE WHEN d.batsman_runs = 6 THEN 1 ELSE 0 END
                ) AS SIXES,

                ROUND(
                    1.0 * SUM(d.batsman_runs) /
                    NULLIF(
                        SUM(
                            CASE
                                WHEN LOWER(TRIM(COALESCE(d.player_dismissed, '')))
                                     = LOWER(TRIM(d.batter))
                                 AND LOWER(TRIM(COALESCE(d.dismissal_kind, '')))
                                     != 'retired hurt'
                                THEN 1 ELSE 0
                            END
                        ), 0
                    ), 2
                ) AS BATTING_AVERAGE,

                ROUND(
                    100.0 * SUM(d.batsman_runs) /
                    NULLIF(
                        SUM(
                            CASE
                                WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                     NOT IN ('wides', 'wide')
                                THEN 1 ELSE 0
                            END
                        ), 0
                    ), 2
                ) AS STRIKE_RATE

            FROM DELIVERIES_RAW d
            JOIN MATCHES_RAW m
                ON d.match_id = m.id

            GROUP BY m.season, d.batter
        """)

        batting_count = cursor.execute(
            "SELECT COUNT(*) FROM IPL_BATTING"
        ).fetchone()[0]

        print("Batting records generated:", batting_count)

        # =====================================
        # 2. BOWLING STATISTICS
        # =====================================

        print("\nCalculating bowling statistics...")

        cursor.execute("DROP TABLE IF EXISTS IPL_BOWLING")

        cursor.execute("""
            CREATE TABLE IPL_BOWLING AS
            SELECT
                m.season AS SEASON,
                d.bowler AS PLAYER,

                SUM(
                    d.batsman_runs +
                    CASE
                        WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                             IN ('byes', 'legbyes', 'penalty')
                        THEN 0
                        ELSE d.extra_runs
                    END
                ) AS RUNS_CONCEDED,

                SUM(
                    CASE
                        WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                             NOT IN (
                                 'wides', 'wide',
                                 'noballs', 'no ball', 'no-balls'
                             )
                        THEN 1
                        ELSE 0
                    END
                ) AS LEGAL_BALLS,

                SUM(
                    CASE
                        WHEN d.is_wicket = 1
                         AND LOWER(TRIM(COALESCE(d.dismissal_kind, '')))
                             NOT IN (
                                 'run out',
                                 'retired hurt',
                                 'retired out',
                                 'obstructing the field',
                                 'timed out'
                             )
                        THEN 1
                        ELSE 0
                    END
                ) AS WICKETS,

                COUNT(DISTINCT
                    CAST(d.match_id AS TEXT) || '-' ||
                    CAST(d.inning AS TEXT)
                ) AS INNINGS,

                ROUND(
                    SUM(
                        CASE
                            WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                 NOT IN (
                                     'wides', 'wide',
                                     'noballs', 'no ball', 'no-balls'
                                 )
                            THEN 1
                            ELSE 0
                        END
                    ) / 6.0, 2
                ) AS OVERS,

                ROUND(
                    1.0 * SUM(
                        d.batsman_runs +
                        CASE
                            WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                 IN ('byes', 'legbyes', 'penalty')
                            THEN 0
                            ELSE d.extra_runs
                        END
                    ) /
                    NULLIF(
                        SUM(
                            CASE
                                WHEN d.is_wicket = 1
                                 AND LOWER(TRIM(COALESCE(d.dismissal_kind, '')))
                                     NOT IN (
                                         'run out',
                                         'retired hurt',
                                         'retired out',
                                         'obstructing the field',
                                         'timed out'
                                     )
                                THEN 1 ELSE 0
                            END
                        ), 0
                    ), 2
                ) AS BOWLING_AVERAGE,

                ROUND(
                    6.0 * SUM(
                        d.batsman_runs +
                        CASE
                            WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                 IN ('byes', 'legbyes', 'penalty')
                            THEN 0
                            ELSE d.extra_runs
                        END
                    ) /
                    NULLIF(
                        SUM(
                            CASE
                                WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                     NOT IN (
                                         'wides', 'wide',
                                         'noballs', 'no ball', 'no-balls'
                                     )
                                THEN 1 ELSE 0
                            END
                        ), 0
                    ), 2
                ) AS ECONOMY,

                ROUND(
                    1.0 * SUM(
                        CASE
                            WHEN LOWER(TRIM(COALESCE(d.extras_type, '')))
                                 NOT IN (
                                     'wides', 'wide',
                                     'noballs', 'no ball', 'no-balls'
                                 )
                            THEN 1 ELSE 0
                        END
                    ) /
                    NULLIF(
                        SUM(
                            CASE
                                WHEN d.is_wicket = 1
                                 AND LOWER(TRIM(COALESCE(d.dismissal_kind, '')))
                                     NOT IN (
                                         'run out',
                                         'retired hurt',
                                         'retired out',
                                         'obstructing the field',
                                         'timed out'
                                     )
                                THEN 1 ELSE 0
                            END
                        ), 0
                    ), 2
                ) AS BOWLING_STRIKE_RATE

            FROM DELIVERIES_RAW d
            JOIN MATCHES_RAW m
                ON d.match_id = m.id

            GROUP BY m.season, d.bowler
        """)

        bowling_count = cursor.execute(
            "SELECT COUNT(*) FROM IPL_BOWLING"
        ).fetchone()[0]

        # Create indexes for faster queries
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_batting_player
            ON IPL_BATTING (PLAYER)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_bowling_player
            ON IPL_BOWLING (PLAYER)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_batting_season
            ON IPL_BATTING (SEASON)
        """)

        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_bowling_season
            ON IPL_BOWLING (SEASON)
        """)

        connection.commit()

        print("Bowling records generated:", bowling_count)

        print("\n================================")
        print("PLAYER STATISTICS GENERATED!")
        print("================================")
        print("IPL_BATTING:", batting_count)
        print("IPL_BOWLING:", bowling_count)

    except Exception:
        connection.rollback()
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    build_player_statistics()
