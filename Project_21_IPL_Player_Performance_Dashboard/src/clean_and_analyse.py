import argparse
from pathlib import Path
import pandas as pd
import numpy as np

ALIASES = {
    "match_id": ["match_id", "id"],
    "season": ["season", "year"],
    "date": ["date", "match_date"],
    "team1": ["team1", "team_1"],
    "team2": ["team2", "team_2"],
    "winner": ["winner", "winning_team"],
    "innings": ["innings", "inning"],
    "batting_team": ["batting_team"],
    "bowling_team": ["bowling_team"],
    "over": ["over"],
    "ball": ["ball"],
    "batter": ["batter", "batsman"],
    "bowler": ["bowler"],
    "non_striker": ["non_striker", "non-striker"],
    "batsman_runs": ["batsman_runs", "batter_runs"],
    "extra_runs": ["extra_runs"],
    "total_runs": ["total_runs"],
    "wide_runs": ["wide_runs"],
    "noball_runs": ["noball_runs", "noballs", "no_ball_runs"],
    "bye_runs": ["bye_runs", "byes"],
    "legbye_runs": ["legbye_runs", "legbyes"],
    "penalty_runs": ["penalty_runs", "penalty"],
    "player_dismissed": ["player_dismissed"],
    "dismissal_kind": ["dismissal_kind"],
    "is_wicket": ["is_wicket"]
}

def find_col(df, canonical, required=False):
    cols = {str(c).strip().lower(): c for c in df.columns}
    for alias in ALIASES.get(canonical, [canonical]):
        if alias.lower() in cols:
            return cols[alias.lower()]
    if required:
        raise ValueError(f"Required column '{canonical}' not found. Available: {list(df.columns)}")
    return None

def rename_known(df, required):
    rename={}
    for key in ALIASES:
        col=find_col(df,key,required=(key in required))
        if col is not None:
            rename[col]=key
    return df.rename(columns=rename)

def numeric(df, cols):
    for c in cols:
        if c in df:
            df[c]=pd.to_numeric(df[c], errors="coerce").fillna(0)
    return df

def prepare_matches(path):
    m=pd.read_csv(path)
    m=rename_known(m, ["match_id"])
    if "date" in m:
        m["date"]=pd.to_datetime(m["date"], errors="coerce", dayfirst=True)
    if "season" not in m:
        if "date" not in m:
            raise ValueError("Matches file needs a season or date column.")
        m["season"]=m["date"].dt.year
    # Prefer the actual match date year when available: Kaggle releases can label
    # seasons as ranges (for example 2007/08), which must not become season 2007.
    if "date" in m and m["date"].notna().any():
        m["season"]=m["date"].dt.year.where(m["date"].notna(), m["season"])
    else:
        m["season"]=m["season"].astype(str).str.extract(r"(\d{4})", expand=False)
    m["season"]=m["season"].fillna("Unknown").astype(str)
    keep=[c for c in ["match_id","season","date","team1","team2","winner"] if c in m]
    m=m[keep].drop_duplicates("match_id")
    return m

def prepare_deliveries(path, matches):
    d=pd.read_csv(path)
    d=rename_known(d, ["match_id","innings","over","ball","batter","bowler","batsman_runs","total_runs"])
    for c in ["extra_runs","wide_runs","noball_runs","bye_runs","legbye_runs","penalty_runs","batsman_runs","total_runs"]:
        if c not in d: d[c]=0
    d=numeric(d, ["innings","over","ball","batsman_runs","extra_runs","total_runs","wide_runs","noball_runs","bye_runs","legbye_runs","penalty_runs"])
    for c in ["batter","bowler","batting_team","bowling_team","dismissal_kind","player_dismissed"]:
        if c not in d: d[c]=pd.NA
        else:
            d[c]=d[c].astype("string").str.strip().replace("", pd.NA)
    # A legal delivery excludes wides and no-balls. A batter ball faced excludes wides.
    d["match_innings"]=d["match_id"].astype(str)+"_"+d["innings"].astype(str)
    d["is_legal_ball"]=((d["wide_runs"]==0)&(d["noball_runs"]==0)).astype(int)
    d["is_ball_faced"]=(d["wide_runs"]==0).astype(int)
    # Old IPL files may not contain is_wicket; dismissal name is the fallback.
    if "is_wicket" in d:
        d["is_wicket"]=pd.to_numeric(d["is_wicket"], errors="coerce").fillna(0).astype(int)
    else:
        d["is_wicket"]=d["player_dismissed"].notna().astype(int)
    # Exclude dismissals not credited to the bowler.
    non_bowler={"run out","retired hurt","obstructing the field","retired out"}
    d["bowler_wicket"]=(
        (d["is_wicket"]==1) &
        (~d["dismissal_kind"].astype("string").str.lower().isin(non_bowler))
    ).astype(int)
    # If dismissal name is missing but player_dismissed exists, count it unless known non-bowler dismissal.
    d["batter_dismissal"]=d["player_dismissed"].notna().astype(int)
    # Runs charged to bowler: exclude byes, legbyes and penalty.
    d["bowler_runs_conceded"]=(d["total_runs"]-d["bye_runs"]-d["legbye_runs"]-d["penalty_runs"]).clip(lower=0)
    d=d.merge(matches[["match_id","season"]],on="match_id",how="left",validate="many_to_one")
    d["season"]=d["season"].fillna("Unknown").astype(str)
    return d

def build_batting(d):
    x=d.groupby(["season","batter"],dropna=False).agg(
        runs=("batsman_runs","sum"),
        balls_faced=("is_ball_faced","sum"),
        dismissals=("batter_dismissal","sum"),
        innings=("match_innings","nunique"),
        fours=("batsman_runs",lambda s:int((s==4).sum())),
        sixes=("batsman_runs",lambda s:int((s==6).sum()))
    ).reset_index().rename(columns={"batter":"player"})
    x["batting_average"]=np.where(x.dismissals>0,x.runs/x.dismissals,np.nan)
    x["strike_rate"]=np.where(x.balls_faced>0,100*x.runs/x.balls_faced,np.nan)
    return x

def build_bowling(d):
    x=d.groupby(["season","bowler"],dropna=False).agg(
        runs_conceded=("bowler_runs_conceded","sum"),
        legal_balls=("is_legal_ball","sum"),
        wickets=("bowler_wicket","sum"),
        innings=("match_id","nunique")
    ).reset_index().rename(columns={"bowler":"player"})
    x["overs"]=x.legal_balls/6
    x["bowling_average"]=np.where(x.wickets>0,x.runs_conceded/x.wickets,np.nan)
    x["economy"]=np.where(x.legal_balls>0,x.runs_conceded*6/x.legal_balls,np.nan)
    x["bowling_strike_rate"]=np.where(x.wickets>0,x.legal_balls/x.wickets,np.nan)
    return x

def quality_report(matches, d):
    checks=[
        ("matches_duplicate_match_id", int(matches["match_id"].duplicated().sum()), "Must be 0 after deduplication"),
        ("deliveries_missing_match_id", int(d["match_id"].isna().sum()), "Investigate source rows"),
        ("deliveries_unknown_season", int((d["season"]=="Unknown").sum()), "Map to match file or document"),
        ("deliveries_missing_batter", int(d["batter"].isna().sum()), "Review data source"),
        ("deliveries_missing_bowler", int(d["bowler"].isna().sum()), "Review data source"),
        ("negative_batsman_runs", int((d["batsman_runs"]<0).sum()), "Review corrections / invalid values"),
        ("negative_total_runs", int((d["total_runs"]<0).sum()), "Review corrections / invalid values"),
        ("wide_and_noball_same_delivery", int(((d["wide_runs"]>0)&(d["noball_runs"]>0)).sum()), "Review source encoding")
    ]
    return pd.DataFrame(checks,columns=["issue","rows_affected","rule_applied"])

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--matches",default="data/raw/matches.csv")
    ap.add_argument("--deliveries",default="data/raw/deliveries.csv")
    ap.add_argument("--out",default="data/clean")
    a=ap.parse_args()
    out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    matches=prepare_matches(a.matches)
    d=prepare_deliveries(a.deliveries,matches)
    batting=build_batting(d); bowling=build_bowling(d)
    quality=quality_report(matches,d)
    # A combined player-season summary with separate batting and bowling measures.
    summary=batting.merge(bowling,on=["season","player"],how="outer")
    for c in ["runs","balls_faced","dismissals","innings_x","fours","sixes","runs_conceded","legal_balls","wickets","innings_y"]:
        if c in summary: summary[c]=summary[c].fillna(0)
    for name,frame in [
        ("matches_clean.csv",matches),("deliveries_clean.csv",d),
        ("batting_player_season.csv",batting),("bowling_player_season.csv",bowling),
        ("player_season_summary.csv",summary),("data_quality_report.csv",quality)
    ]:
        frame.to_csv(out/name,index=False)
    print("Pipeline complete. Review data_quality_report.csv before analysis.")
    print("\nTop 5 run scorers by season (sample output from supplied data):")
    print(batting.sort_values(["season","runs"],ascending=[True,False]).groupby("season").head(5).to_string(index=False))
    print("\nTop 5 wicket takers by season:")
    print(bowling.sort_values(["season","wickets"],ascending=[True,False]).groupby("season").head(5).to_string(index=False))
    print("\nNext: compare five selected player-season rows with official IPL statistics.")

if __name__=="__main__":
    main()
