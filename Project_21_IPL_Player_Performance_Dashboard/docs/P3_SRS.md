# P3 — Software Requirements Specification (SRS)

## 1. Introduction
The system converts IPL match and delivery records into validated player-season performance summaries and an interactive analytical dashboard.

## 2. Users
- Student analyst/developer: imports data, runs cleaning, SQL and validation.
- Project evaluator: reviews KPIs, queries, data quality and dashboard.
- Dashboard viewer: filters seasons and compares players.

## 3. Functional requirements
| ID | Requirement | Priority | Acceptance evidence |
|---|---|---|---|
| FR-01 | Read match and delivery CSV files | High | Pipeline loads selected Kaggle files |
| FR-02 | Standardise known source column aliases | High | Canonical clean columns created |
| FR-03 | Generate data-quality report | High | Issues and rows affected exported |
| FR-04 | Calculate batting player-season measures | High | Runs, average and strike rate available |
| FR-05 | Calculate bowling player-season measures | High | Wickets, average and economy available |
| FR-06 | Load analytical data into Oracle | High | Tables and views query successfully |
| FR-07 | Rank players with tied ranks preserved | High | DENSE_RANK output verified |
| FR-08 | Compare player performance in Power BI | High | Comparison page and slicers work |
| FR-09 | Validate five player-season records | High | Completed official-stat verification sheet |
| FR-10 | Export charts and insight summary | Medium | Notebook/report outputs saved |

## 4. Non-functional requirements
| ID | Requirement | Measure |
|---|---|---|
| NFR-01 | Reproducibility | Same input files and code produce same outputs |
| NFR-02 | Data integrity | Match IDs unique; no orphan match IDs after review |
| NFR-03 | Usability | Dashboard has labelled visuals and slicers |
| NFR-04 | Traceability | Dataset citation, cleaning rules and QA log retained |
| NFR-05 | Performance | Aggregated model used for dashboard overview |
| NFR-06 | Portability | Python requirements and setup steps documented |

## 5. Data assumptions
- Each delivery row represents one ball/event record as supplied by the dataset.
- `batsman_runs`/`batter_runs` represent batter runs; `total_runs` includes extras.
- Wides are excluded from balls faced; wides and no-balls are excluded from legal bowling balls.
- Byes and leg-byes are not charged to the bowler.
- Dismissal-type mapping must be reviewed if the selected dataset uses non-standard labels.

## 6. Constraints
The project requires access to Python, Oracle Database/SQL Developer and Power BI Desktop. A `.pbix` must be authored in Power BI Desktop. Kaggle account/access may be needed to download the selected dataset.
