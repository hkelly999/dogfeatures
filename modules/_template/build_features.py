"""
Module: [MODULE_NAME]
Description: [What this module builds]
Output: deliveries/YYYY-MM-DD_[module]_features.parquet
"""

import pandas as pd
import numpy as np
from pathlib import Path

# -- Config ------------------------------------------------------------------
DATA_DIR = Path("data")       # Symlink to S:\Modelling\Datasets
OUTPUT_DIR = Path("deliveries")

# -- Load Data ---------------------------------------------------------------

def load_data() -> pd.DataFrame:
    """Load source data for feature computation."""
    # TODO: Load from DATA_DIR
    raise NotImplementedError


# -- Feature Computation -----------------------------------------------------

def compute_features(df: pd.DataFrame) -> pd.DataFrame:
    """Compute module features. Returns DataFrame with FormId + feature columns."""
    # TODO: Implement feature logic
    raise NotImplementedError


# -- Main --------------------------------------------------------------------

if __name__ == "__main__":
    print("Loading data...")
    df = load_data()
    print(f"  {len(df):,} rows loaded")

    print("Computing features...")
    features = compute_features(df)
    print(f"  {len(features.columns) - 1} features computed")

    output_path = OUTPUT_DIR / "YYYY-MM-DD_module_features.parquet"
    features.to_parquet(output_path, index=False)
    print(f"  Saved to {output_path}")
