# Project No. 21 — IPL / Cricket Player Performance Dashboard

**Domain:** Sports and Entertainment  
**Technology route:** Python + Oracle SQL + Power BI + Excel  
**Purpose:** Analyse IPL player batting and bowling performance by season and provide an interactive player-comparison dashboard.

## Important data note
The project list specifies an IPL dataset from Kaggle and requires five-player verification against official statistics. No source dataset was attached with the project brief. Therefore, this repository contains a schema-flexible import/cleaning pipeline, Oracle scripts, Power BI measures, Excel templates, test fixtures and documentation. It does **not** claim that the included test fixture is official IPL data. Download a compatible Kaggle dataset and place its match and ball-by-ball CSVs in `data/raw/` before running the full analysis.

## Folder structure
- `data/raw/` — place Kaggle CSVs here (`matches.csv` and `deliveries.csv`)
- `data/clean/` — generated clean CSVs and quality report
- `src/` — Python cleaning, aggregation and validation
- `sql/` — Oracle DDL, load staging guidance, views and business queries
- `powerbi/` — DAX measures and Power BI / Excel dashboard build guides
- `docs/` — synopsis, SRS, KPI definitions, data dictionary, test plan and report outline
- `notebooks/` — Jupyter notebook to run the pipeline
- `tests/` — small synthetic test fixture (not official IPL statistics)

## 1. Dataset setup
1. Download an IPL dataset from Kaggle containing a match-level CSV and a ball-by-ball deliveries CSV. A common dataset format uses `matches.csv` and `deliveries.csv`.
2. Keep the downloaded files' original names or rename them to `matches.csv` and `deliveries.csv`.
3. Copy them into `data/raw/`.
4. Review the Kaggle dataset's licence and cite the exact dataset page, author and download date in your final report.
5. Do not combine datasets with different match/ball schemas without documenting the source and transformations.

## 2. Environment
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Run
```bash
python src/clean_and_analyse.py --matches data/raw/matches.csv --deliveries data/raw/deliveries.csv --out data/clean
```

Outputs:
- `matches_clean.csv`
- `deliveries_clean.csv`
- `batting_player_season.csv`
- `bowling_player_season.csv`
- `data_quality_report.csv`
- `player_season_summary.csv`

The script prints the five-player sample reconciliation values for inspection. Verify those values against the official IPL statistics source for the **same season and format** before claiming acceptance.

## 4. Oracle SQL
1. Create a schema/user in Oracle Database.
2. Run `sql/01_schema.sql`.
3. Import `matches_clean.csv` into `STG_MATCHES` and `deliveries_clean.csv` into `STG_DELIVERIES` using SQL Developer's Import Data wizard.
4. Run `sql/02_load_data.sql`, then `sql/03_views.sql`, then `sql/04_analysis_queries.sql`.
5. Compare SQL totals to Python outputs. Differences must be resolved before dashboard publication.

## 5. Power BI
Use **Get Data → Text/CSV** to import the clean CSVs, or connect to Oracle tables/views. Follow `powerbi/POWER_BI_BUILD_GUIDE.md`, import `powerbi/measures.dax` through Modeling → New measure, and save your report as `IPL_Player_Performance_Dashboard.pbix`.

A `.pbix` is a native Power BI Desktop file. It must be created and saved in Power BI Desktop; this package supplies the model design, measures and build instructions, not a falsely labelled placeholder PBIX.

## 6. Excel
Use `docs/Project_Control_and_QA.xlsx` for data dictionary, KPI definitions, six-week plan, five-player verification and test execution log. The clean CSVs can also be opened directly in Excel.

## 7. Submission checklist
- [ ] Kaggle dataset source, author, URL, licence and download date recorded
- [ ] Python pipeline run successfully on the selected dataset
- [ ] Data quality report reviewed and exceptions documented
- [ ] Five players checked against official IPL statistics (same season)
- [ ] Oracle tables and views created; SQL outputs reconcile with Python
- [ ] Power BI report built with slicers and drill-through
- [ ] Excel control workbook completed
- [ ] Screenshots, insights summary, README and demo video prepared
- [ ] Git repository contains source, SQL, docs and a dataset download guide (do not commit large restricted datasets or credentials)

## Metric conventions
- **Runs:** sum of batter runs, not total team runs.
- **Balls faced:** deliveries faced excluding wides. No-balls count as balls faced under the convention used here.
- **Batting average:** batter runs divided by dismissals credited as a batter; not-out innings do not count as dismissals. If never dismissed, average is blank/NULL rather than infinity.
- **Strike rate:** batter runs / balls faced × 100; blank if balls faced is zero.
- **Bowling balls:** legal balls only; wides and no-balls are excluded.
- **Bowler wickets:** wickets credited to the bowler; run out, retired hurt, obstructing the field and retired out are excluded.
- **Economy:** bowler-conceded runs / legal balls × 6. Byes and leg-byes are not charged to the bowler.
- Season definitions are taken from the match file; if the file uses a date rather than a season field, season is derived from the match date and must be reviewed for season-boundary edge cases.
