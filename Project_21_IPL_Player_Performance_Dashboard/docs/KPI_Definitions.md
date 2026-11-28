# KPI definitions

| KPI | Formula | Interpretation |
|---|---|---|
| Batter Runs | SUM(batsman_runs) | Runs credited to the batter |
| Balls Faced | Count delivery rows where wide_runs = 0 | Balls faced under the project's convention |
| Dismissals | Count rows with player_dismissed | Not-out innings are not dismissals |
| Batting Average | Batter Runs / Dismissals | Runs per dismissal; blank if no dismissal |
| Strike Rate | Batter Runs / Balls Faced × 100 | Runs per 100 balls; blank if no balls |
| Fours | Count batter-run events equal to 4 | Boundary count; validate source convention |
| Sixes | Count batter-run events equal to 6 | Six count |
| Bowler Wickets | Dismissals credited to bowler | Excludes run out, retired hurt, obstructing field, retired out |
| Legal Balls | Count deliveries excluding wides and no-balls | Bowling workload |
| Runs Conceded | Total runs less byes, leg-byes and penalty | Runs charged to bowler |
| Bowling Average | Runs Conceded / Bowler Wickets | Runs per wicket |
| Economy | Runs Conceded × 6 / Legal Balls | Runs per over |
| Bowling Strike Rate | Legal Balls / Bowler Wickets | Balls per wicket |

**Important:** Some official scorecards and third-party datasets may use different edge-case conventions or include/exclude penalty runs differently. Document the exact source and reconcile differences before declaring the KPI verified.
