# P2 — Project synopsis

## Abstract
This project analyses IPL cricket performance using Python, Oracle SQL, Excel and Power BI. Match and ball-by-ball data will be cleaned, transformed and aggregated into player-season batting and bowling statistics. Oracle SQL will support ranking and aggregation queries, while Power BI will provide an interactive dashboard for season trends, top performers and player comparisons. Five player-season records will be manually checked against official IPL statistics.

## Objectives
See `P1_Problem_Statement_and_Objectives.md`.

## Tools
Python (pandas, NumPy, Jupyter), Oracle Database/SQL Developer, Microsoft Excel and Power BI Desktop.

## Data source
A Kaggle IPL dataset with match-level and ball-by-ball CSVs. Record exact Kaggle title, author, URL, licence and download date after selecting and downloading the dataset. Verify selected player totals against the official IPL statistics pages for the same season.

## Deliverables
Problem statement, KPI definitions, star schema/ER diagram, Python cleaning script and notebook, Oracle DDL/views/queries, Power BI dashboard, Excel QA workbook, data-quality report, insights summary and README.

## Six-week plan
| Week | Work | Output |
|---|---|---|
| 1 | Select Kaggle data, document source, define KPIs and SRS | Synopsis, SRS, raw data |
| 2 | Profile, clean and validate source files in Python | Clean CSVs, quality report |
| 3 | Design Oracle star schema, load tables, create views | Schema, ERD, SQL outputs |
| 4 | Perform analysis and build charts/notebook | EDA notebook, insights |
| 5 | Build Power BI model, DAX and dashboard pages | PBIX draft |
| 6 | Reconcile five players, test edge cases, finalise report and demo | QA workbook, final PBIX, report, demo |

## Risks and controls
- Different Kaggle files may use different column names: use alias mapping and inspect source schema.
- Historical data may be incomplete: document coverage and do not infer missing values.
- Official statistics may use different filters or definitions: compare same season and disclose differences.
- Large delivery data may slow Power BI: use aggregated player-season tables for overview pages.
