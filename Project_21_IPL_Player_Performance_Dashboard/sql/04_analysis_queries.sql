
-- ==========================================
-- 1. TOP 10 BATSMEN BY TOTAL IPL RUNS
-- ==========================================

SELECT
    PLAYER,
    SUM(RUNS) AS TOTAL_RUNS,
    SUM(FOURS) AS TOTAL_FOURS,
    SUM(SIXES) AS TOTAL_SIXES,
    ROUND(
        100.0 * SUM(RUNS) / NULLIF(SUM(BALLS_FACED), 0), 2
    ) AS STRIKE_RATE
FROM IPL_BATTING
GROUP BY PLAYER
ORDER BY TOTAL_RUNS DESC
LIMIT 10;


-- ==========================================
-- 2. TOP 10 BOWLERS BY TOTAL WICKETS
-- ==========================================

SELECT
    PLAYER,
    SUM(WICKETS) AS TOTAL_WICKETS,
    SUM(RUNS_CONCEDED) AS RUNS_CONCEDED,
    ROUND(
        6.0 * SUM(RUNS_CONCEDED) /
        NULLIF(SUM(LEGAL_BALLS), 0), 2
    ) AS ECONOMY
FROM IPL_BOWLING
GROUP BY PLAYER
ORDER BY TOTAL_WICKETS DESC
LIMIT 10;


-- ==========================================
-- 3. SEASON-WISE TOP 5 BATSMEN
-- ==========================================

SELECT *
FROM (
    SELECT
        SEASON,
        PLAYER,
        SUM(RUNS) AS TOTAL_RUNS,
        DENSE_RANK() OVER (
            PARTITION BY SEASON
            ORDER BY SUM(RUNS) DESC
        ) AS PLAYER_RANK
    FROM IPL_BATTING
    GROUP BY SEASON, PLAYER
)
WHERE PLAYER_RANK <= 5
ORDER BY SEASON, PLAYER_RANK;


-- ==========================================
-- 4. SEASON-WISE TOP 5 BOWLERS
-- ==========================================

SELECT *
FROM (
    SELECT
        SEASON,
        PLAYER,
        SUM(WICKETS) AS TOTAL_WICKETS,
        DENSE_RANK() OVER (
            PARTITION BY SEASON
            ORDER BY SUM(WICKETS) DESC
        ) AS PLAYER_RANK
    FROM IPL_BOWLING
    GROUP BY SEASON, PLAYER
)
WHERE PLAYER_RANK <= 5
ORDER BY SEASON, PLAYER_RANK;


-- ==========================================
-- 5. PLAYER BATTING COMPARISON
-- Change player names as required
-- ==========================================

SELECT
    PLAYER,
    SUM(RUNS) AS TOTAL_RUNS,
    ROUND(
        SUM(RUNS) * 1.0 /
        NULLIF(SUM(DISMISSALS), 0), 2
    ) AS BATTING_AVERAGE,
    ROUND(
        100.0 * SUM(RUNS) /
        NULLIF(SUM(BALLS_FACED), 0), 2
    ) AS STRIKE_RATE
FROM IPL_BATTING
WHERE PLAYER IN ('V Kohli', 'RG Sharma')
GROUP BY PLAYER;


-- ==========================================
-- 6. SEASON-WISE TOTAL RUNS
-- ==========================================

SELECT
    SEASON,
    SUM(RUNS) AS TOTAL_RUNS
FROM IPL_BATTING
GROUP BY SEASON
ORDER BY SEASON;
