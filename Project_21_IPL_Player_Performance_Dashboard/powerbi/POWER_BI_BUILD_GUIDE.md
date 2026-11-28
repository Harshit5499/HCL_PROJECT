# Power BI build guide

## Import
Recommended beginner route: Home → Get Data → Text/CSV. Import:
- `matches_clean.csv`
- `batting_player_season.csv`
- `bowling_player_season.csv`

For match and player-level filtering, also import `deliveries_clean.csv` only if your machine can handle the file size. For a lighter model, use the pre-aggregated batting and bowling tables.

## Model
Create a shared `DimSeason` table (distinct season values). Relate it one-to-many to both batting and bowling tables. Keep player names as text. If using the delivery fact table, create a `DimPlayer` table with distinct batter/bowler names and role-playing relationships (or separate Batter and Bowler dimensions). Avoid ambiguous bidirectional relationships.

## Suggested report pages
1. **IPL Overview:** KPI cards (runs, wickets, players, seasons), season trend, top 10 batters, top 10 bowlers.
2. **Batting Performance:** player ranking table, runs vs strike rate scatter, average and boundary visuals.
3. **Player Comparison:** two player slicers or a player field parameter, batting and bowling comparison, season filter.

## Slicers and interactions
Add Season, Player, Team (if present) and Innings slicers. Enable cross-filtering. Add drill-through on Player to a player detail page. Add report title and dataset citation in a footer.

## DAX
Copy measures from `measures.dax` using Modeling → New measure. If your imported table names differ, update names in the formulas.

## Validation before publishing
- Compare Power BI totals with Python CSV totals and Oracle SQL results.
- Check the five official player-season comparisons in the Excel verification sheet.
- Confirm not-outs do not inflate dismissals; ties share rank; missing/zero balls produce blank strike rate rather than infinity.
- Save as `IPL_Player_Performance_Dashboard.pbix`.
