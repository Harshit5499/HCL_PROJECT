# Excel analysis route (supporting workbook)

The primary interactive dashboard is Power BI, as selected for Option A. Excel is used for source inspection, reconciliation, QA tracking and a reproducible pivot-based summary.

1. Open `data/clean/batting_player_season.csv` in Excel and format it as a Table named `Batting`.
2. Open `data/clean/bowling_player_season.csv` and format it as a Table named `Bowling`.
3. Create PivotTables from each table. For batting: Rows = player, Columns/Filter = season, Values = Sum of runs, Sum of balls_faced, Sum of dismissals. Add calculated fields or adjacent formulas for average and strike rate using `=IFERROR(Runs/Dismissals,"")` and `=IFERROR(Runs/Balls_Faced*100,"")`.
4. For bowling: Rows = player, Filter = season, Values = Sum of wickets, runs_conceded and legal_balls. Calculate economy as `=IFERROR(Runs_Conceded*6/Legal_Balls,"")`.
5. Insert bar charts for top run scorers and wicket takers. Add Season and Player slicers (PivotTable Analyze → Insert Slicer).
6. Use the `5 Player Verification` and `Test Execution` tabs in `Project_Control_and_QA.xlsx` to record the validation evidence.
7. Save a separate workbook as `IPL_Player_Performance_Excel_Summary.xlsx` if an Excel dashboard is required for demonstration.

Do not calculate batting average by dividing runs by innings: not-out innings must not count as dismissals.
