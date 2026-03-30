"""
M30W2 State Parquet Diagnostic Scan
Before building anything, understand exactly what's in the state parquets:
  1. Column inventory per state
  2. Join key availability (RunId / DogId / RaceId / MeetingDate)
  3. Row counts vs V3 valid_run_ids
  4. Coverage of key weather columns
  5. Sample values to understand units/scale
  6. Overlap with features already in V3 (avoid duplication)
"""
import pandas as pd
import numpy as np
from pathlib import Path
from sklearn.metrics import roc_auc_score

VALID_IDS_PATH = r'S:\Modelling\Docs\Mick\valid_run_ids.parquet'
B3_PATH        = r'S:\Modelling\Docs\Mick\m30d_b3_cap_fixed_v1.parquet'
V3_PATH        = r'S:\Modelling\Docs\Mick\HEATH_DELIVERY_V15_WADJ_v3.parquet'
M30W2_DIR      = r'S:\Modelling\Docs\Mick\M30W2\Joined'

STATE_FILES = {
    'NSW': r'S:\Modelling\Docs\Mick\M30W2\Joined\NSW_Master_M30W2_join.parquet',
    'QLD': r'S:\Modelling\Docs\Mick\M30W2\Joined\QLD_Master_M30W2_join.parquet',
    'WA':  r'S:\Modelling\Docs\Mick\M30W2\Joined\WA_Master_M30W2_join.parquet',
    'TAS': r'S:\Modelling\Docs\Mick\M30W2\Joined\TAS_Master_M30W2_join.parquet',
    'NT':  r'S:\Modelling\Docs\Mick\M30W2\Joined\NT_Master_M30W2_join.parquet',
}

# ── LOAD VALID IDS & V3 COLUMNS ───────────────────────────────────────────────
print('Loading valid run IDs...')
valid = pd.read_parquet(VALID_IDS_PATH, columns=['RunId','MeetingDate'])
valid['MeetingDate'] = pd.to_datetime(valid['MeetingDate'])
valid_ids = set(valid['RunId'])
cutoff = valid['MeetingDate'].quantile(0.80)
holdout_ids = set(valid[valid['MeetingDate'] > cutoff]['RunId'])
print(f'Valid: {len(valid_ids):,}  Holdout: {len(holdout_ids):,}')

# Get V3 column list to detect duplicates
import pyarrow.parquet as pq
v3_cols = set(pq.read_schema(V3_PATH).names)
print(f'V3 columns: {len(v3_cols)}')

def auc_s(y, x, inv=False):
    df = pd.DataFrame({'y':y,'x':x}).replace([np.inf,-np.inf], np.nan).dropna()
    if df['y'].sum() < 20 or df['y'].nunique() < 2: return np.nan
    return roc_auc_score(df['y'], df['x'] if not inv else -df['x'])

# ── SCAN EACH STATE PARQUET ───────────────────────────────────────────────────
all_dfs = []
all_cols = {}

print('\n' + '='*70)
print('SECTION 1: PER-STATE COLUMN INVENTORY')
print('='*70)

for state, path in STATE_FILES.items():
    p = Path(path)
    if not p.exists():
        print(f'  ❌ {state}: MISSING — {path}')
        continue

    df = pd.read_parquet(path)
    size_mb = p.stat().st_size / 1e6
    all_cols[state] = set(df.columns)

    print(f'\n  === {state} ({size_mb:.1f}MB  {len(df):,} rows  {len(df.columns)} cols) ===')

    # Join key check
    join_keys = ['RunId','DogId','RaceId','MeetingDate']
    found_keys = [k for k in join_keys if k in df.columns]
    missing_keys = [k for k in join_keys if k not in df.columns]
    print(f'  Join keys found  : {found_keys}')
    if missing_keys:
        print(f'  Join keys MISSING: {missing_keys}')

    # Check overlap with valid_run_ids
    if 'RunId' in df.columns:
        overlap = len(set(df['RunId']).intersection(valid_ids))
        pct = overlap / len(valid_ids) * 100
        print(f'  RunId overlap    : {overlap:,} / {len(valid_ids):,} ({pct:.1f}% of clean dataset)')

    # Non-join columns
    feat_cols = [c for c in df.columns if c not in join_keys]
    already_in_v3 = [c for c in feat_cols if c in v3_cols]
    new_cols = [c for c in feat_cols if c not in v3_cols]
    print(f'  Feature cols     : {len(feat_cols)}')
    print(f'  Already in V3    : {len(already_in_v3)}  {already_in_v3[:5]}{"..." if len(already_in_v3)>5 else ""}')
    print(f'  NEW cols         : {len(new_cols)}')
    print(f'  New col names    : {new_cols}')

    # Coverage stats on new cols
    if new_cols and 'RunId' in df.columns:
        sub = df[df['RunId'].isin(valid_ids)]
        print(f'  Coverage (on valid rows):')
        for col in new_cols[:15]:  # first 15
            cov = sub[col].notna().mean()
            dtype = str(df[col].dtype)
            sample = df[col].dropna().iloc[0] if df[col].notna().any() else 'all null'
            print(f'    {col:<45} {cov*100:>5.1f}%  dtype={dtype}  sample={sample}')

    all_dfs.append(df)

# ── SECTION 2: COLUMN CONSISTENCY ACROSS STATES ───────────────────────────────
print('\n' + '='*70)
print('SECTION 2: COLUMN CONSISTENCY ACROSS STATES')
print('='*70)

if all_cols:
    # Find columns common to all states
    common = set.intersection(*all_cols.values()) if len(all_cols) > 1 else list(all_cols.values())[0]
    print(f'\n  Columns in ALL states ({len(common)}):')
    for c in sorted(common):
        print(f'    {c}')

    # Columns only in some states
    all_union = set.union(*all_cols.values())
    partial = all_union - common
    if partial:
        print(f'\n  Columns NOT in all states ({len(partial)}):')
        for c in sorted(partial):
            states_with = [s for s, cols in all_cols.items() if c in cols]
            print(f'    {c:<45} only in: {states_with}')

# ── SECTION 3: CONCAT AND VALIDATE ────────────────────────────────────────────
print('\n' + '='*70)
print('SECTION 3: NATIONAL CONCAT PREVIEW')
print('='*70)

if all_dfs:
    # Attempt concat
    try:
        national = pd.concat(all_dfs, ignore_index=True)
        print(f'  Concat rows    : {len(national):,}')
        print(f'  Concat cols    : {len(national.columns)}')

        if 'RunId' in national.columns:
            # Overlap with valid_run_ids
            overlap = len(set(national['RunId']).intersection(valid_ids))
            pct = overlap / len(valid_ids) * 100
            print(f'  Valid RunId overlap: {overlap:,} / {len(valid_ids):,} ({pct:.1f}%)')

            # Duplicates
            dup = national['RunId'].duplicated().sum()
            print(f'  Duplicate RunIds   : {dup:,}')

            # Missing from M30W2 (states not covered)
            missing = len(valid_ids - set(national['RunId']))
            print(f'  Valid runs NOT in M30W2: {missing:,} ({missing/len(valid_ids)*100:.1f}%)')
            print(f'  (These are likely VIC, SA, ACT races not covered by M30W2)')

    except Exception as e:
        print(f'  ❌ Concat failed: {e}')
        print(f'  Column mismatch likely — states have different schemas')

# ── SECTION 4: QUICK AUC ON NEW FEATURES ─────────────────────────────────────
print('\n' + '='*70)
print('SECTION 4: QUICK AUC ON NEW FEATURES (vs FinishPosition)')
print('='*70)

# Load outcomes
b3_out = pd.read_parquet(B3_PATH, columns=['RunId','FinishPosition'])
b3_out = b3_out[b3_out['RunId'].isin(valid_ids)].copy()
b3_out['win'] = (b3_out['FinishPosition'] == 1).astype(int)
cutoff_ids = set(valid[valid['MeetingDate'] > cutoff]['RunId'])

for state, path in STATE_FILES.items():
    p = Path(path)
    if not p.exists(): continue
    df = pd.read_parquet(path)
    if 'RunId' not in df.columns: continue

    feat_cols = [c for c in df.columns
                 if c not in ['RunId','DogId','RaceId','MeetingDate']
                 and c not in v3_cols]
    if not feat_cols: continue

    merged = df[['RunId'] + feat_cols].merge(b3_out, on='RunId', how='inner')
    hold = merged[merged['RunId'].isin(cutoff_ids)]
    if len(hold) < 100: continue

    print(f'\n  {state} new features (holdout):')
    for col in feat_cols:
        auc = auc_s(hold['win'], hold[col])
        if np.isnan(auc):
            auc = auc_s(hold['win'], hold[col], inv=True)
        cov = merged[col].notna().mean()
        if not np.isnan(auc):
            star = '🌟' if auc >= 0.60 else ('✓' if auc >= 0.55 else '')
            print(f'    {col:<45} AUC={auc:.4f}  cov={cov*100:.0f}%  {star}')

# ── SECTION 5: WHAT'S NOT COVERED ─────────────────────────────────────────────
print('\n' + '='*70)
print('SECTION 5: STATE COVERAGE SUMMARY')
print('='*70)

# Which tracks/states are in valid_run_ids but NOT in M30W2
b3_states = pd.read_parquet(B3_PATH, columns=['RunId','TrackCode'])
b3_states = b3_states[b3_states['RunId'].isin(valid_ids)]

if all_dfs and 'RunId' in national.columns:
    m30w2_run_ids = set(national['RunId'])
    covered = b3_states[b3_states['RunId'].isin(m30w2_run_ids)]
    uncovered = b3_states[~b3_states['RunId'].isin(m30w2_run_ids)]

    print(f'\n  Covered by M30W2:')
    print(covered['TrackCode'].value_counts().head(15).to_string())
    print(f'\n  NOT covered (likely VIC/SA):')
    print(uncovered['TrackCode'].value_counts().head(15).to_string())

print('\n=== M30W2 SCAN COMPLETE ===')
print('Next: decide whether to concat as-is, fill missing states, or build VIC/SA separately')