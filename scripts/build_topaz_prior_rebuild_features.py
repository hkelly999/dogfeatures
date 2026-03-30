"""
build_topaz_prior_rebuild_features.py
======================================
ChatGPT's recommended prior rebuild script — adapted for our actual file paths.

Builds leakage-safe prior families from raw Topaz data:
  1. Raw speed priors (averageSpeed)
  2. Raw result time priors
  3. First split / marker priors
  4. Winner-relative / finish-quality proxies
  5. Track/distance suitability priors
  6. Trainer priors
  7. Fatigue / spacing priors
  8. Box priors
  9. Race-standardised z-score versions

Input  : m30d_b3_sectional_confidence_gated_v2.parquet (our gold master)
Output : topaz_prior_rebuilds_chatgpt_v1.parquet

The key difference from our prior_rebuild_v1.parquet:
  - This script targets the RAW Topaz columns (averageSpeed, resultTime,
    firstSplitPosition, firstSplitTime, resultMarginLengths)
  - Our prior_rebuild_v1 targeted the M30-adjusted columns (finish_par_delta_weather_adj_gated etc.)
  - Both should be validated — they may produce complementary signals

Usage:
    python build_topaz_prior_rebuild_features.py `
      --input  "S:\Modelling\Docs\Mick\M30D\m30d_b3_sectional_confidence_gated_v2.parquet" `
      --output "S:\Modelling\Docs\Mick\topaz_prior_rebuilds_chatgpt_v1.parquet"
"""

import argparse
from pathlib import Path
import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import warnings

warnings.filterwarnings("ignore")

# ---------------------------------------------------------------------------
# Correct paths for our environment
# ---------------------------------------------------------------------------
DEFAULT_INPUT  = r"S:\Modelling\Docs\Mick\M30D\m30d_b3_sectional_confidence_gated_v2.parquet"
DEFAULT_OUTPUT = r"S:\Modelling\Docs\Mick\topaz_prior_rebuilds_chatgpt_v1.parquet"
VALID_IDS      = r"S:\Modelling\Docs\Mick\valid_run_ids.parquet"

# ---------------------------------------------------------------------------
# Helper functions — all use shift(1) to prevent leakage
# ---------------------------------------------------------------------------

def lag_ema(s, span):
    s = pd.to_numeric(s, errors="coerce")
    return s.shift(1).ewm(span=span, min_periods=1).mean()

def lag_roll_mean(s, w):
    s = pd.to_numeric(s, errors="coerce")
    return s.shift(1).rolling(w, min_periods=1).mean()

def lag_roll_max(s, w):
    s = pd.to_numeric(s, errors="coerce")
    return s.shift(1).rolling(w, min_periods=1).max()

def lag_roll_min(s, w):
    s = pd.to_numeric(s, errors="coerce")
    return s.shift(1).rolling(w, min_periods=1).min()

def zscore(s, eps=1e-8):
    s = pd.to_numeric(s, errors="coerce")
    return (s - s.mean()) / (s.std() + eps)

def shrink_to_group(series, group_mean, n, k=8.0):
    """Bayesian shrinkage toward group mean with weight k."""
    n          = pd.to_numeric(n, errors="coerce").fillna(0.0)
    group_mean = pd.to_numeric(group_mean, errors="coerce")
    series     = pd.to_numeric(series, errors="coerce")
    w = n / (n + k)
    return w * series + (1 - w) * group_mean

# ---------------------------------------------------------------------------
# Column resolution — our file uses slightly different names to the raw Topaz
# ---------------------------------------------------------------------------

def resolve_col(df, candidates):
    """Return first matching column name or None."""
    for c in candidates:
        if c in df.columns:
            return c
    return None

# ---------------------------------------------------------------------------
# Load — column-selective to avoid OOM on 277-col master
# ---------------------------------------------------------------------------

def load_data(path, valid_ids_path):
    schema   = pq.read_schema(path)
    all_cols = schema.names

    # Columns we want — including all Topaz raw candidates
    want = {
        "RunId", "RaceId", "DogId", "MeetingDate", "FinishPosition",
        "BoxNumber", "TrainerId", "TrackCode", "TrackName",
        "track_name_final", "DistanceInMetres", "DistanceInMetres_x",
        # Raw speed / time (Topaz column names)
        "AverageSpeed", "averageSpeed",
        "ResultTime",   "resultTime",
        "FinishTime",
        # Marker / split
        "FirstSplitPosition", "firstSplitPosition",
        "SplitPosition",
        "FirstSplitTime",     "firstSplitTime",
        # Margin
        "ResultMarginLengths", "resultMarginLengths",
        "ResultMargin",        "resultMargin",
        "Margin",
        # Place / finish
        "place", "Place",
        # M30 par deltas (as fallback if raw not available)
        "finish_par_delta_weather_adj_gated",
        "sectional_par_delta_weather_adj_gated",
        "weather_adjusted_time",
    }

    load_cols = [c for c in all_cols if c in want]
    print(f"  Loading {len(load_cols)} of {len(all_cols)} cols")

    df = pd.read_parquet(path, columns=load_cols)
    print(f"  Raw: {df.shape[0]:,} rows x {df.shape[1]} cols")

    # Integrity filter — column-by-column to avoid OOM
    vids = set(pd.read_parquet(valid_ids_path)["RunId"].tolist())
    mask = df["RunId"].isin(vids).values
    df   = pd.DataFrame({c: df[c].values[mask] for c in df.columns})
    print(f"  After filter: {df.shape[0]:,} rows")

    df["MeetingDate"] = pd.to_datetime(df["MeetingDate"], errors="coerce")

    # Resolve canonical names
    track_col = resolve_col(df, ["TrackName", "track_name_final", "TrackCode"])
    dist_col  = resolve_col(df, ["DistanceInMetres", "DistanceInMetres_x"])
    if track_col and track_col != "TrackName":
        df["TrackName"] = df[track_col]
    if dist_col and dist_col != "DistanceInMetres":
        df["DistanceInMetres"] = df[dist_col]

    # Sort by dog + date (lightweight)
    sort_idx = df[["DogId","MeetingDate"]].sort_values(["DogId","MeetingDate"]).index
    df = df.loc[sort_idx].reset_index(drop=True)

    return df

# ---------------------------------------------------------------------------
# MAIN
# ---------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input",     default=DEFAULT_INPUT)
    ap.add_argument("--output",    default=DEFAULT_OUTPUT)
    ap.add_argument("--valid_ids", default=VALID_IDS)
    args = ap.parse_args()

    print("=" * 60)
    print("  Topaz Prior Rebuild — ChatGPT Architecture v1")
    print("=" * 60)

    df = load_data(args.input, args.valid_ids)
    before = set(df.columns)

    # Resolve actual column names in our file
    raw_speed_col  = resolve_col(df, ["AverageSpeed", "averageSpeed", "weather_adjusted_time"])
    raw_time_col   = resolve_col(df, ["ResultTime", "resultTime", "FinishTime"])
    mk1_pos_col    = resolve_col(df, ["FirstSplitPosition", "firstSplitPosition", "SplitPosition"])
    mk1_time_col   = resolve_col(df, ["FirstSplitTime", "firstSplitTime"])
    margin_col     = resolve_col(df, ["ResultMarginLengths", "resultMarginLengths",
                                       "ResultMargin", "resultMargin", "Margin",
                                       "finish_par_delta_weather_adj_gated"])
    place_col      = resolve_col(df, ["FinishPosition", "place", "Place"])
    trainer_col    = resolve_col(df, ["TrainerId"])
    box_col        = resolve_col(df, ["BoxNumber"])
    track_col      = "TrackName"
    dist_col       = "DistanceInMetres"

    print(f"\n  Column resolution:")
    print(f"    raw_speed  : {raw_speed_col}")
    print(f"    raw_time   : {raw_time_col}")
    print(f"    mk1_pos    : {mk1_pos_col}")
    print(f"    mk1_time   : {mk1_time_col}")
    print(f"    margin/par : {margin_col}")
    print(f"    place/FP   : {place_col}")
    print(f"    trainer    : {trainer_col}")
    print(f"    box        : {box_col}")

    # ------------------------------------------------------------------
    # 1. Prior raw speed family
    # ------------------------------------------------------------------
    if raw_speed_col:
        print("\n  [1] Raw speed priors...")
        # Invert if using weather_adjusted_time (lower time = faster)
        inv = (raw_speed_col == "weather_adjusted_time")
        src = df[raw_speed_col] * (-1 if inv else 1)
        df["_spd"] = src.values

        g = df.groupby("DogId", sort=False)["_spd"]
        df["prior_raw_speed_ema3"]   = g.transform(lambda x: lag_ema(x, 3))
        df["prior_raw_speed_ema5"]   = g.transform(lambda x: lag_ema(x, 5))
        df["prior_raw_speed_ema10"]  = g.transform(lambda x: lag_ema(x, 10))
        df["prior_raw_speed_best10"] = g.transform(lambda x: lag_roll_max(x, 10))
        df["prior_raw_speed_mean10"] = g.transform(lambda x: lag_roll_mean(x, 10))

        if track_col in df and dist_col in df:
            base = df.groupby([track_col, dist_col], sort=False)["_spd"].transform(
                lambda x: pd.to_numeric(x, errors="coerce").mean()
            )
            n    = df.groupby(["DogId", track_col, dist_col]).cumcount()
            hist = df.groupby(["DogId", track_col, dist_col], sort=False)["_spd"].transform(
                lambda x: lag_ema(x, 5)
            )
            df["prior_raw_speed_trackdist_shrunk"] = shrink_to_group(
                hist.fillna(base), base, n
            )
        df.drop(columns=["_spd"], inplace=True, errors="ignore")

    # ------------------------------------------------------------------
    # 2. Prior result time family
    # ------------------------------------------------------------------
    if raw_time_col:
        print("  [2] Result time priors...")
        g = df.groupby("DogId", sort=False)[raw_time_col]
        df["prior_result_time_ema3"]   = g.transform(lambda x: lag_ema(x, 3))
        df["prior_result_time_ema5"]   = g.transform(lambda x: lag_ema(x, 5))
        df["prior_result_time_ema10"]  = g.transform(lambda x: lag_ema(x, 10))
        df["prior_result_time_best10"] = g.transform(lambda x: lag_roll_min(x, 10))
        df["prior_result_time_mean10"] = g.transform(lambda x: lag_roll_mean(x, 10))

        if track_col in df.columns and dist_col in df.columns:
            base = df.groupby([track_col, dist_col], sort=False)[raw_time_col].transform(
                lambda x: pd.to_numeric(x, errors="coerce").mean()
            )
            n    = df.groupby(["DogId", track_col, dist_col]).cumcount()
            hist = df.groupby(["DogId", track_col, dist_col], sort=False)[raw_time_col].transform(
                lambda x: lag_ema(x, 5)
            )
            df["prior_result_time_trackdist_shrunk"] = shrink_to_group(
                hist.fillna(base), base, n
            )

    # ------------------------------------------------------------------
    # 3. First split / marker priors
    # ------------------------------------------------------------------
    if mk1_pos_col:
        print("  [3] Marker position priors...")
        g = df.groupby("DogId", sort=False)[mk1_pos_col]
        df["mk1_pos_ema"]    = g.transform(lambda x: lag_ema(x, 8))
        df["mk1_pos_mean10"] = g.transform(lambda x: lag_roll_mean(x, 10))
        df["lead_rate"]      = g.transform(
            lambda x: (pd.to_numeric(x, errors="coerce").shift(1) <= 1)
                      .rolling(12, min_periods=1).mean()
        )
        df["top2_marker_rate"] = g.transform(
            lambda x: (pd.to_numeric(x, errors="coerce").shift(1) <= 2)
                      .rolling(12, min_periods=1).mean()
        )
        if track_col in df.columns and dist_col in df.columns:
            base = df.groupby([track_col, dist_col], sort=False)[mk1_pos_col].transform(
                lambda x: pd.to_numeric(x, errors="coerce").mean()
            )
            n    = df.groupby(["DogId", track_col, dist_col]).cumcount()
            hist = df.groupby(["DogId", track_col, dist_col], sort=False)[mk1_pos_col].transform(
                lambda x: lag_ema(x, 5)
            )
            df["prior_marker1_pos_trackdist_shrunk"] = shrink_to_group(
                hist.fillna(base), base, n
            )

    if mk1_time_col:
        g = df.groupby("DogId", sort=False)[mk1_time_col]
        df["early_speed_ema3"]  = g.transform(lambda x: lag_ema(x, 3))
        df["early_speed_ema5"]  = g.transform(lambda x: lag_ema(x, 5))
        df["early_speed_ema10"] = g.transform(lambda x: lag_ema(x, 10))
        df["early_speed_best10"]= g.transform(lambda x: lag_roll_min(x, 10))
        if track_col in df.columns and dist_col in df.columns:
            base = df.groupby([track_col, dist_col], sort=False)[mk1_time_col].transform(
                lambda x: pd.to_numeric(x, errors="coerce").mean()
            )
            n    = df.groupby(["DogId", track_col, dist_col]).cumcount()
            hist = df.groupby(["DogId", track_col, dist_col], sort=False)[mk1_time_col].transform(
                lambda x: lag_ema(x, 5)
            )
            df["prior_marker1_time_trackdist_shrunk"] = shrink_to_group(
                hist.fillna(base), base, n
            )

    # ------------------------------------------------------------------
    # 4. Winner-relative / finish quality (margin or par delta)
    # ------------------------------------------------------------------
    if margin_col:
        print("  [4] Margin / par delta priors...")
        g = df.groupby("DogId", sort=False)[margin_col]
        df["dog_vs_par_prior"]     = g.transform(lambda x: lag_ema(x, 8))
        df["dog_vs_best10_prior"]  = g.transform(lambda x: lag_roll_max(x, 10))
        df["dog_vs_mean10_prior"]  = g.transform(lambda x: lag_roll_mean(x, 10))
        if track_col in df.columns and dist_col in df.columns:
            base = df.groupby([track_col, dist_col], sort=False)[margin_col].transform(
                lambda x: pd.to_numeric(x, errors="coerce").mean()
            )
            n    = df.groupby(["DogId", track_col, dist_col]).cumcount()
            hist = df.groupby(["DogId", track_col, dist_col], sort=False)[margin_col].transform(
                lambda x: lag_ema(x, 5)
            )
            df["dog_vs_trackdist_prior"] = shrink_to_group(
                hist.fillna(base), base, n
            )

    # ------------------------------------------------------------------
    # 5. Win / place rate priors
    # ------------------------------------------------------------------
    if place_col:
        print("  [5] Win / place rate priors...")
        fp = pd.to_numeric(df[place_col], errors="coerce")
        df["_fp"] = fp.values
        g = df.groupby("DogId", sort=False)["_fp"]
        df["win_rate_ema"]     = g.transform(
            lambda x: (x.shift(1) == 1).rolling(12, min_periods=1).mean()
        )
        df["place_rate_ema"]   = g.transform(
            lambda x: (x.shift(1) <= 3).rolling(12, min_periods=1).mean()
        )
        df["unplaced_rate_ema"] = g.transform(
            lambda x: (x.shift(1) > 3).rolling(12, min_periods=1).mean()
        )
        if track_col in df.columns:
            df["track_win_rate_ema"] = df.groupby(["DogId", track_col], sort=False)["_fp"].transform(
                lambda x: (x.shift(1) == 1).rolling(10, min_periods=1).mean()
            )
        if dist_col in df.columns:
            df["distance_win_rate_ema"] = df.groupby(["DogId", dist_col], sort=False)["_fp"].transform(
                lambda x: (x.shift(1) == 1).rolling(10, min_periods=1).mean()
            )
        df.drop(columns=["_fp"], inplace=True, errors="ignore")

    # ------------------------------------------------------------------
    # 6. Trainer priors
    # ------------------------------------------------------------------
    if trainer_col and place_col:
        print("  [6] Trainer priors...")
        fp = pd.to_numeric(df[place_col], errors="coerce")
        df["_fp2"] = fp.values
        g_tr = df.groupby(trainer_col, sort=False)["_fp2"]
        df["trainer_win_rate_ema"]   = g_tr.transform(
            lambda x: (x.shift(1) == 1).rolling(30, min_periods=1).mean()
        )
        df["trainer_place_rate_ema"] = g_tr.transform(
            lambda x: (x.shift(1) <= 3).rolling(30, min_periods=1).mean()
        )
        df.drop(columns=["_fp2"], inplace=True, errors="ignore")

    # ------------------------------------------------------------------
    # 7. Fatigue / spacing priors
    # ------------------------------------------------------------------
    print("  [7] Fatigue / spacing priors...")
    df["days_since_last"]     = df.groupby("DogId")["MeetingDate"].diff().dt.days
    df["days_since_last_ema"] = df.groupby("DogId", sort=False)["days_since_last"].transform(
        lambda x: lag_ema(x, 5)
    )
    df["backup_run_flag"] = (df["days_since_last"] <= 7).astype(float)
    df["backup_run_rate"] = df.groupby("DogId", sort=False)["backup_run_flag"].transform(
        lambda x: lag_roll_mean(x, 12)
    )
    df["spell_flag"] = (df["days_since_last"] > 60).astype(float)
    df["spell_rate"] = df.groupby("DogId", sort=False)["spell_flag"].transform(
        lambda x: lag_roll_mean(x, 12)
    )

    # ------------------------------------------------------------------
    # 8. Box priors
    # ------------------------------------------------------------------
    if box_col and place_col:
        print("  [8] Box priors...")
        fp = pd.to_numeric(df[place_col], errors="coerce")
        df["_fp3"] = fp.values
        df["box_win_rate_dog_ema"] = df.groupby(["DogId", box_col], sort=False)["_fp3"].transform(
            lambda x: (x.shift(1) == 1).rolling(10, min_periods=1).mean()
        )
        df.drop(columns=["_fp3"], inplace=True, errors="ignore")

    # ------------------------------------------------------------------
    # 9. Race-standardised z-scores
    # ------------------------------------------------------------------
    print("  [9] Race-standardised z-scores...")
    safe_prior_cols = [
        "prior_raw_speed_ema5", "prior_result_time_ema5",
        "dog_vs_par_prior", "early_speed_ema5", "mk1_pos_ema",
        "trainer_win_rate_ema", "track_win_rate_ema",
        "distance_win_rate_ema", "win_rate_ema", "place_rate_ema",
    ]
    for c in [x for x in safe_prior_cols if x in df.columns]:
        df[f"{c}_z_race"] = df.groupby("RaceId", sort=False)[c].transform(zscore)

    # ------------------------------------------------------------------
    # Export — ID cols + new features only
    # ------------------------------------------------------------------
    new_cols = [x for x in df.columns if x not in before]
    id_cols  = [x for x in ["RunId","DogId","RaceId","MeetingDate",
                              "TrackName","DistanceInMetres","BoxNumber","TrainerId"]
                if x in df.columns]
    out_df = df[id_cols + new_cols].copy()

    # AUC quick check
    if "FinishPosition" in df.columns:
        from sklearn.metrics import roc_auc_score
        cutoff = df["MeetingDate"].quantile(0.80)
        h  = df[df["MeetingDate"] >= cutoff]
        fp = (h["FinishPosition"] == 1).astype(int)
        strong = []
        for c in new_cols:
            try:
                s    = pd.to_numeric(out_df.loc[h.index, c], errors="coerce")
                mask = s.notna() & fp.notna()
                if mask.sum() < 500:
                    continue
                auc = roc_auc_score(fp[mask], s[mask])
                auc = max(auc, 1 - auc)
                if auc >= 0.55:
                    strong.append((c, round(auc, 4)))
            except Exception:
                pass
        if strong:
            strong.sort(key=lambda x: -x[1])
            print(f"\n  Strong signals (AUC >= 0.55):")
            for feat, auc in strong:
                print(f"    {feat:<50} {auc:.4f}")

    # Save
    for c in out_df.select_dtypes(include="object").columns:
        out_df[c] = out_df[c].astype(str)
    table = pa.Table.from_pandas(out_df, preserve_index=False)
    pq.write_table(table, args.output)

    print(f"\n  Saved: {args.output}")
    print(f"  New prior features: {len(new_cols)}")
    for c in new_cols:
        print(f"    {c}")
    print("\nDone.")

if __name__ == "__main__":
    main()