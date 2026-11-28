# Data dictionary

## Match-level source (canonical output: matches_clean.csv)
| Field | Type | Description |
|---|---|---|
| match_id | integer/string | Unique match identifier |
| season | string | IPL season/year |
| date | date/string | Match date, if present |
| team1 | string | First participating team |
| team2 | string | Second participating team |
| winner | string | Winning team, if available |

## Delivery-level clean output (deliveries_clean.csv)
| Field | Type | Description |
|---|---|---|
| match_id | integer | Match key |
| season | string | Season inherited from match table |
| innings | integer | Innings number |
| over, ball | numeric | Source over/ball notation |
| batter, bowler, non_striker | string | Player names |
| batting_team, bowling_team | string | Team names |
| batsman_runs, total_runs | integer | Batter runs and total delivery runs |
| wide_runs, noball_runs, bye_runs, legbye_runs, penalty_runs | integer | Extra categories |
| is_legal_ball | 0/1 | 1 unless wide or no-ball |
| is_ball_faced | 0/1 | 1 unless wide |
| player_dismissed | string | Dismissed player, if any |
| dismissal_kind | string | Dismissal type |
| bowler_wicket | 0/1 | Wicket credited to bowler |
| batter_dismissal | 0/1 | Batter dismissal count |
| bowler_runs_conceded | integer | Total less byes, leg-byes and penalty |

## Aggregates
`batting_player_season.csv`: season, player, runs, balls_faced, dismissals, innings (distinct matches faced), fours, sixes, batting_average, strike_rate.

`bowling_player_season.csv`: season, player, runs_conceded, legal_balls, wickets, innings (distinct matches bowled), overs, bowling_average, economy, bowling_strike_rate.
