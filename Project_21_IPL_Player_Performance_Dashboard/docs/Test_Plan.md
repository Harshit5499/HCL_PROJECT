# Test plan and acceptance criteria

| Test ID | Scenario | Expected result |
|---|---|---|
| TC-01 | Batter has not-out innings | Not-out does not increment dismissals; average uses dismissals only |
| TC-02 | Player never dismissed | Batting average is blank/NULL, not infinity |
| TC-03 | Equal runs/wickets | DENSE_RANK gives tied players the same rank |
| TC-04 | Missing balls/zero balls faced | Strike rate is blank, not divide-by-zero |
| TC-05 | Wide delivery | Excluded from balls faced and legal bowling balls |
| TC-06 | No-ball delivery | Counted as a ball faced; excluded from legal bowling balls |
| TC-07 | Bye/leg-bye | Not charged to bowler runs conceded |
| TC-08 | Run out | Batter dismissal counted; bowler wicket not credited |
| TC-09 | Unknown match ID | Flagged in quality report / investigated |
| TC-10 | Five official player-season samples | Runs, average and strike rate match official same-season figures or documented discrepancy |

## Acceptance criteria from project list
1. Runs, average and strike rate correct for five sample players.
2. Top performers by season correctly shown.
3. Player comparison page is available.
4. Not-out innings, tied rankings and missing balls data are explicitly tested.
5. Python, Oracle and Power BI totals reconcile.

## Test execution log
Use the `Test Execution` sheet in `Project_Control_and_QA.xlsx`. Record actual result, pass/fail, evidence file and tester/date.
