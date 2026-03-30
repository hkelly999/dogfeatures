# Mick's Feature Engineering Workspace — Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Set up a structured VS Code Python workspace at `S:\Workspaces\features` for feature engineer Mick, organizing ~120 files from his unstructured dump into a clean project with git tracking.

**Architecture:** Single VS Code workspace root with folders for docs (specs/references/integration/research), modules (m25-m30 + standalone features), deliveries, audits, scripts, and notebooks. Git tracks everything except parquets and venv. Files are copied from `S:\Modelling\Docs\Mick`, originals stay untouched.

**Tech Stack:** Python (pandas, pyarrow, jupyter, numpy, scikit-learn, matplotlib), VS Code, Git

---

### Task 1: Initialize Git Repo and Core Config Files

**Files:**
- Create: `.gitignore`
- Create: `requirements.txt`
- Create: `dog-features.code-workspace`
- Create: `.vscode/settings.json`

**Step 1: Initialize git and connect remote**

```bash
cd S:/Workspaces/features
git init
git remote add origin https://github.com/hkelly999/dogfeatures.git
```

**Step 2: Create .gitignore**

```
# Python
.venv/
__pycache__/
*.pyc
*.pyo
.ipynb_checkpoints/

# Large binary data
*.parquet

# Data symlink
data/

# IDE
.vs/

# OS
Thumbs.db
desktop.ini
```

**Step 3: Create requirements.txt**

```
pandas
pyarrow
jupyter
numpy
scikit-learn
matplotlib
```

**Step 4: Create dog-features.code-workspace**

```json
{
    "folders": [
        {
            "path": "."
        }
    ],
    "settings": {
        "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe",
        "editor.formatOnSave": true,
        "editor.tabSize": 4,
        "files.exclude": {
            "**/__pycache__": true,
            "**/.ipynb_checkpoints": true,
            ".venv": true
        },
        "files.associations": {
            "*.parquet": "parquet"
        },
        "jupyter.notebookFileRoot": "${workspaceFolder}"
    },
    "extensions": {
        "recommendations": [
            "ms-python.python",
            "ms-python.vscode-pylance",
            "ms-toolsai.jupyter",
            "mechatroner.rainbow-csv",
            "nicecalc.vscode-parquet-viewer",
            "tht13.html-preview-vscode"
        ]
    }
}
```

**Step 5: Create .vscode/settings.json**

```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/.venv/Scripts/python.exe",
    "python.analysis.typeCheckingMode": "basic",
    "editor.rulers": [120],
    "files.trimTrailingWhitespace": true
}
```

**Step 6: Commit**

```bash
git add .gitignore requirements.txt dog-features.code-workspace .vscode/settings.json docs/plans/
git commit -m "feat: initialize workspace with git config, requirements, and VS Code settings"
```

---

### Task 2: Create Directory Structure

**Step 1: Create all directories**

```bash
cd S:/Workspaces/features
mkdir -p docs/specs docs/references docs/integration docs/research
mkdir -p modules/m25_composite_pace modules/m26_box_priors modules/m27_structural_state
mkdir -p modules/m28_meta_confidence modules/m29_market
mkdir -p modules/m30_weather/m30_phase1 modules/m30_weather/m30b_wind_geometry
mkdir -p modules/m30_weather/m30d_sectional/FinalPack modules/m30_weather/m30d_sectional/FinalPack_CAPFixed
mkdir -p modules/m30_weather/m30d_sectional/StraightTrackTest modules/m30_weather/m30d_sectional/StraightTrackTest_CAPFixed
mkdir -p modules/m30_weather/m30e_meeting_bias modules/m30_weather/m30f_interactions
mkdir -p modules/m30_weather/m30w2_weather_v2/Joined
mkdir -p modules/alpharace modules/_template modules/_standalone_features
mkdir -p deliveries audits/forensic_sweep scripts notebooks
```

**Step 2: Create .gitkeep in empty directories**

```bash
for dir in notebooks; do
    touch "S:/Workspaces/features/$dir/.gitkeep"
done
```

**Step 3: Commit**

```bash
git add -A
git commit -m "feat: create directory structure for modules, docs, deliveries, audits"
```

---

### Task 3: Create Module Template

**Files:**
- Create: `modules/_template/README.md`
- Create: `modules/_template/build_features.py`
- Create: `modules/_template/explore.ipynb`

**Step 1: Create template README.md**

```markdown
# Module: [MODULE_NAME]

## Purpose
[One-line description of what this module does]

## Features
| Feature Name | Type | Range | Description |
|---|---|---|---|
| feature_1 | continuous | [0, 1] | Description |

## Specialist Destination
[Base / Behavior / Context / Uncertainty]

## Delivery Status
- [ ] Feature engineering complete
- [ ] Parquet delivered to `deliveries/`
- [ ] Spec HTML written
- [ ] Integrated into puntX by Heath

## Data Dependencies
- `S:\Modelling\Datasets\...`

## Notes
[Any additional context]
```

**Step 2: Create template build_features.py**

```python
"""
Module: [MODULE_NAME]
Description: [What this module builds]
Output: deliveries/YYYY-MM-DD_[module]_features.parquet
"""

import pandas as pd
import numpy as np
from pathlib import Path

# ── Config ──────────────────────────────────────────────────────────────
DATA_DIR = Path("data")       # Symlink to S:\Modelling\Datasets
OUTPUT_DIR = Path("deliveries")

# ── Load Data ───────────────────────────────────────────────────────────

def load_data() -> pd.DataFrame:
    """Load source data for feature computation."""
    # TODO: Load from DATA_DIR
    raise NotImplementedError


# ── Feature Computation ────────────────────────────────────────────────

def compute_features(df: pd.DataFrame) -> pd.DataFrame:
    """Compute module features. Returns DataFrame with FormId + feature columns."""
    # TODO: Implement feature logic
    raise NotImplementedError


# ── Main ────────────────────────────────────────────────────────────────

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
```

**Step 3: Create template explore.ipynb**

Create a minimal Jupyter notebook (JSON format) with a starter cell.

```json
{
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": ["# Module: [MODULE_NAME]\n", "\n", "Exploration notebook for feature development."]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "metadata": {},
   "outputs": [],
   "source": ["import pandas as pd\n", "import numpy as np\n", "from pathlib import Path\n", "\n", "DATA_DIR = Path(\"../../data\")"]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "name": "python",
   "version": "3.11.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 4
}
```

**Step 4: Commit**

```bash
git add modules/_template/
git commit -m "feat: add module starter template (README, build script, notebook)"
```

---

### Task 4: Copy Docs — Specs

**Step 1: Copy module spec HTMLs from S:\Modelling\Docs\Mick to docs/specs/**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/docs/specs"

cp "$SRC/m16_raceshapeengine_module_spec_v1_1.html" "$DEST/"
cp "$SRC/m16_raceshapeengine_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m17_chaosinterference_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m18_fatiguerecovery_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m19_opponentstrength_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m20_rolearchetypes_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m21_executiondelta_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m22_tracktransferability_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m23_pacestatelatent_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m24_firststarter_module_spec_v1_1_csharp.html" "$DEST/"
cp "$SRC/m25_completion_pack.html" "$DEST/"
cp "$SRC/m26_boxpriorspack_module_spec_v1_1_csharp.html" "$DEST/"
```

**Step 2: Commit**

```bash
git add docs/specs/
git commit -m "docs: add module spec HTMLs (m16-m26)"
```

---

### Task 5: Copy Docs — References

**Step 1: Copy reference files**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/docs/references"

cp "$SRC/skynetdogs_feature_build_roadmap_v1_1.html" "$DEST/"
cp "$SRC/skynetdogs_feature_build_roadmap_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_master_feature_registry.html" "$DEST/"
cp "$SRC/skynetdogs_master_feature_inventory_v1_1.html" "$DEST/"
cp "$SRC/skynetdogs_feature_universe_map.html" "$DEST/"
cp "$SRC/skynet_dogs_architecture_v1.5.html" "$DEST/"
cp "$SRC/SkynetDogs_Phase2_Architecture.html" "$DEST/"
cp "$SRC/master_feature_manifest.csv" "$DEST/"
cp "$SRC/master_feature_manifest_final.csv" "$DEST/"
cp "$SRC/SkynetDogs_Master_Feature_Registry.csv" "$DEST/"
cp "$SRC/skynetdogs_full_engineering_blueprint.html" "$DEST/"
cp "$SRC/skynetdogs_recovery_commands_pack_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_recovery_docs_index_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_future_module_docs_index_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_master_feature_recovery_register_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_integration_sequence_post_m24_v1_1_csharp.html" "$DEST/"
cp "$SRC/skynetdogs_family_gap_audit_v1_1_csharp.html" "$DEST/"
```

**Step 2: Commit**

```bash
git add docs/references/
git commit -m "docs: add reference docs (roadmaps, registries, recovery, blueprints)"
```

---

### Task 6: Copy Docs — Integration

**Step 1: Copy integration briefs**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/docs/integration"

cp "$SRC/HEATH_INTEGRATION_BRIEF_V1_5.html" "$DEST/"
cp "$SRC/HEATH_INTEGRATION_BRIEF_V1_5_FINAL.html" "$DEST/"
cp "$SRC/HEATH_INTEGRATION_BRIEF_V1_5_PRODUCTION.html" "$DEST/"
cp "$SRC/HEATH_INTEGRATION_BRIEF_V1_5_PRODUCTION_MCv3.html" "$DEST/"
cp "$SRC/HEATH_FINAL_INTEGRATION_PACK_v15_plus.html" "$DEST/"
cp "$SRC/skynetdogs_v1.5_heath_integration_brief.html" "$DEST/"
cp "$SRC/SkynetDogs_V3_Integration_Brief.html" "$DEST/"
cp "$SRC/heaths_phase2_wire_list.csv" "$DEST/"
```

**Step 2: Commit**

```bash
git add docs/integration/
git commit -m "docs: add Heath integration briefs and wire list"
```

---

### Task 7: Copy Docs — Research

**Step 1: Copy research/exploratory files**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/docs/research"

cp "$SRC/AI Game Solving Deep Dive.txt" "$DEST/"
cp "$SRC/Claude Game Solving Module Ideas.txt" "$DEST/"
cp "$SRC/Pluribus Protocol.txt" "$DEST/"
cp "$SRC/What is Pluribus.txt" "$DEST/"
cp "$SRC/SkynetDogs_Pluribus_Protocol_Implementation_Handoff.html" "$DEST/"
cp "$SRC/SkynetDogs_Race_Simulation_Visual_OnePager.pdf" "$DEST/"
cp "$SRC/SkynetDogs_Counterfactual_Superset_Architecture_Pack.html" "$DEST/"
cp "$SRC/SkynetDogs_Counterfactual_V1_Implementation_Checklist.html" "$DEST/"
cp "$SRC/compounding_edge.html" "$DEST/"
cp "$SRC/alpharace-value_head.html" "$DEST/"
cp "$SRC/xg_deck.html" "$DEST/"
cp "$SRC/xfin_final_module_pack.html" "$DEST/"
cp "$SRC/SkynetDogs_xFin_Module_Spec.html" "$DEST/"
cp "$SRC/skynetdogs_deepmind_highlevel.py" "$DEST/"
cp "$SRC/SkynetDogs_M10_WAdj_TrueSkill.html" "$DEST/"
```

**Step 2: Commit**

```bash
git add docs/research/
git commit -m "docs: add research docs (Pluribus, AlphaRace, xFin, counterfactual, game solving)"
```

---

### Task 8: Copy Module Files — M25 through M28

**Step 1: Copy M25 CompositePaceStructure**

```bash
SRC="S:/Modelling/Docs/Mick"
cp "$SRC/Features_M25_CompositePaceStructure.cs" "S:/Workspaces/features/modules/m25_composite_pace/"
cp "$SRC/M25_CompositePaceStructure_HeathStyle.html" "S:/Workspaces/features/modules/m25_composite_pace/"
cp "$SRC/Integrate_M25_CommandPack.ps1" "S:/Workspaces/features/modules/m25_composite_pace/"
cp "$SRC/m25_kmeans_clusters.parquet" "S:/Workspaces/features/modules/m25_composite_pace/"
```

**Step 2: Copy M26 BoxPriors**

```bash
cp "$SRC/Features_M26_BoxPriorsPack.cs" "S:/Workspaces/features/modules/m26_box_priors/"
cp "$SRC/m26_box_priors.parquet" "S:/Workspaces/features/modules/m26_box_priors/"
```

**Step 3: Copy M27 StructuralState**

```bash
cp "$SRC/Features_M27_StructuralStatePack.cs" "S:/Workspaces/features/modules/m27_structural_state/"
cp "$SRC/m27_forgive_sack_flags.parquet" "S:/Workspaces/features/modules/m27_structural_state/"
```

**Step 4: Copy M28 MetaConfidence**

```bash
cp "$SRC/Features_M28_MetaConfidencePack.cs" "S:/Workspaces/features/modules/m28_meta_confidence/"
```

**Step 5: Commit (non-parquet files only — parquets excluded by .gitignore)**

```bash
git add modules/m25_composite_pace/ modules/m26_box_priors/ modules/m27_structural_state/ modules/m28_meta_confidence/
git commit -m "feat: add module files for M25-M28 (CS stubs, HTMLs, scripts)"
```

---

### Task 9: Copy Module Files — M29 Market

**Step 1: Copy M29 files**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/modules/m29_market"

cp "$SRC/SkynetDogs_M29_Market_Module.html" "$DEST/"
cp "$SRC/SkynetDogs_M29_Market_Module_Specification.html" "$DEST/"
cp "$SRC/SkynetDogs_M29_Market_Optimisation_DropIn_Implementation_Spec.html" "$DEST/"
cp "$SRC/SkynetDogs_M29_Market_Optimisation_Engineering_Pack.html" "$DEST/"
cp "$SRC/SkynetDogs_M29_Market_Optimisation_Extension.html" "$DEST/"
```

**Step 2: Commit**

```bash
git add modules/m29_market/
git commit -m "feat: add M29 Market module spec and engineering docs"
```

---

### Task 10: Copy Module Files — M30 Weather (all sub-modules)

**Step 1: Copy M30 root files**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/modules/m30_weather"

cp "$SRC/SkynetDogs_M30_Module_Spec.html" "$DEST/"
cp "$SRC/SkynetDogs_M30_Upgraded_Features.html" "$DEST/"
cp "$SRC/M30WeatherProvider.cs" "$DEST/"
cp "$SRC/IM30WeatherProvider.cs" "$DEST/"
cp "$SRC/skynetdogs_m30_weather_upgrade_engineering_pipeline.py" "$DEST/"
```

**Step 2: Copy M30 Phase1**

```bash
cp "$SRC/M30_Phase1/m30_phase1_weather_features.csv" "$DEST/m30_phase1/"
```

**Step 3: Copy M30B WindGeometry**

```bash
cp "$SRC/M30B_WindGeometry/m30b_trackid_mapping.csv" "$DEST/m30b_wind_geometry/"
cp "$SRC/M30B_WindGeometry/m30b_wind_geometry_features.csv" "$DEST/m30b_wind_geometry/"
```

**Step 4: Copy M30D Sectional (all subfolders)**

```bash
# Root M30D CSVs and parquets
cp "$SRC/M30D/m30d_b_sectional_par_enhanced.csv" "$DEST/m30d_sectional/"
cp "$SRC/M30D/m30d_b3_cap_fixed_summary_v1.csv" "$DEST/m30d_sectional/"
cp "$SRC/M30D/m30d_b3_sectional_confidence_gated.csv" "$DEST/m30d_sectional/"
cp "$SRC/M30D/m30d_b3_sectional_confidence_gated_v2.parquet" "$DEST/m30d_sectional/"

# FinalPack
cp "$SRC/M30D/FinalPack/m30d_final_production_feature_pack.parquet" "$DEST/m30d_sectional/FinalPack/"
cp "$SRC/M30D/FinalPack/m30d_final_production_feature_pack_summary.csv" "$DEST/m30d_sectional/FinalPack/"
cp "$SRC/M30D/FinalPack/m30d_final_production_feature_pack_v2.parquet" "$DEST/m30d_sectional/FinalPack/"
cp "$SRC/M30D/FinalPack/m30d_final_production_feature_pack_summary_v2.csv" "$DEST/m30d_sectional/FinalPack/"

# FinalPack_CAPFixed
cp "$SRC/M30D/FinalPack_CAPFixed/m30d_final_production_feature_pack_v2.parquet" "$DEST/m30d_sectional/FinalPack_CAPFixed/"
cp "$SRC/M30D/FinalPack_CAPFixed/m30d_final_production_feature_pack_summary_v2.csv" "$DEST/m30d_sectional/FinalPack_CAPFixed/"

# StraightTrackTest
cp "$SRC/M30D/StraightTrackTest/"* "$DEST/m30d_sectional/StraightTrackTest/"

# StraightTrackTest_CAPFixed
cp "$SRC/M30D/StraightTrackTest_CAPFixed/"* "$DEST/m30d_sectional/StraightTrackTest_CAPFixed/"

# Root-level M30D files (outside M30D subfolder)
cp "$SRC/m30d_b2_sectional_par_fixed.csv" "$DEST/m30d_sectional/"
cp "$SRC/m30d_b3_sectional_confidence_gated_v2.csv" "$DEST/m30d_sectional/"
cp "$SRC/m30d_weather_adjusted_times.csv" "$DEST/m30d_sectional/"
cp "$SRC/m30d_weather_adjusted_times.parquet" "$DEST/m30d_sectional/"
cp "$SRC/m30d_b3_cap_fixed_v1.parquet" "$DEST/m30d_sectional/"
cp "$SRC/m30d_b3_sectional_confidence_gated_v3.parquet" "$DEST/m30d_sectional/"
```

**Step 5: Copy M30E MeetingBias**

```bash
cp "$SRC/M30E/m30e_meeting_bias_forensics.csv" "$DEST/m30e_meeting_bias/"
cp "$SRC/M30E/m30e_race_bias_forensics.csv" "$DEST/m30e_meeting_bias/"
```

**Step 6: Copy M30F Interactions**

```bash
cp "$SRC/M30F/m30f_next_start_interactions.parquet" "$DEST/m30f_interactions/"
```

**Step 7: Copy M30W2 Weather v2**

```bash
cp "$SRC/scan_m30w2_state_parquets.py" "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/m30w2_join_summary.csv" "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/m30w2_phase1_weather_features.csv" "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/m30w2_missing_tracks_top50_by_file.csv" "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/m30w2_weather_keys_debug.csv" "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/"*.parquet "$DEST/m30w2_weather_v2/"
cp "$SRC/M30W2/Joined/m30w2_join_summary.csv" "$DEST/m30w2_weather_v2/Joined/"
cp "$SRC/M30W2/Joined/"*.parquet "$DEST/m30w2_weather_v2/Joined/"
```

**Step 8: Commit**

```bash
git add modules/m30_weather/
git commit -m "feat: add M30 Weather module with all sub-modules (m30b, m30d, m30e, m30f, m30w2)"
```

---

### Task 11: Copy Module Files — AlphaRace and Standalone Features

**Step 1: Copy AlphaRace**

```bash
SRC="S:/Modelling/Docs/Mick"
cp "$SRC/AlphaRace/"*.parquet "S:/Workspaces/features/modules/alpharace/"
```

**Step 2: Copy standalone feature parquets**

```bash
DEST="S:/Workspaces/features/modules/_standalone_features"

# m_* feature files
cp "$SRC"/m_*.parquet "$DEST/"

# mc_raceshape versions
cp "$SRC"/mc_raceshape_*.parquet "$DEST/"

# Numbered module features
cp "$SRC/m07_cusum_changepoint_features.parquet" "$DEST/"
cp "$SRC/m09_deception_expanded.parquet" "$DEST/"
cp "$SRC/m09_overvaluation_composites.parquet" "$DEST/"
cp "$SRC/m10_wadj_trueskill_features.parquet" "$DEST/"

# Other standalone parquets
cp "$SRC/missing_modules_v1.parquet" "$DEST/"
cp "$SRC/prior_rebuild_v1.parquet" "$DEST/"
cp "$SRC/wxp_block_v1.parquet" "$DEST/"
cp "$SRC/valid_race_ids.parquet" "$DEST/"
cp "$SRC/valid_run_ids.parquet" "$DEST/"
```

**Step 3: Commit (nothing to commit — all parquets gitignored, but verify)**

```bash
git status
# Should show nothing to commit for this task (all .parquet files)
```

---

### Task 12: Copy Deliveries

**Step 1: Copy HEATH_DELIVERY parquets**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/deliveries"

cp "$SRC"/HEATH_DELIVERY_*.parquet "$DEST/"
```

**Step 2: Verify files are present but gitignored**

```bash
ls -la "S:/Workspaces/features/deliveries/"
git status  # Should show clean — parquets ignored
```

---

### Task 13: Copy Audits

**Step 1: Copy audit CSVs**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/audits"

cp "$SRC/Audits/other_bucket_audit.csv" "$DEST/"
cp "$SRC/Audits/xfin_leakage_audit.csv" "$DEST/"
```

**Step 2: Copy forensic sweep outputs**

```bash
cp "$SRC/Forensic_Sweep_Outputs/"* "$DEST/forensic_sweep/"
```

**Step 3: Commit**

```bash
git add audits/
git commit -m "docs: add audit CSVs and forensic sweep outputs"
```

---

### Task 14: Copy Scripts

**Step 1: Copy standalone Python scripts**

```bash
SRC="S:/Modelling/Docs/Mick"
DEST="S:/Workspaces/features/scripts"

cp "$SRC/build_topaz_prior_rebuild_features.py" "$DEST/"
cp "$SRC/skynetdogs_topaz_transfer_list.py" "$DEST/"
cp "$SRC/skynetdogs_unbuilt_module_inventory.py" "$DEST/"
```

**Step 2: Commit**

```bash
git add scripts/
git commit -m "feat: add standalone utility scripts (topaz, transfer list, module inventory)"
```

---

### Task 15: Create Data Symlink

**Step 1: Create directory symlink to datasets**

```bash
# On Windows, use cmd mklink /D for directory symlink
cmd //c "mklink /D \"S:\Workspaces\features\data\" \"S:\Modelling\Datasets\""
```

**Step 2: Verify symlink works**

```bash
ls "S:/Workspaces/features/data/" | head -10
```

**Step 3: Verify data/ is gitignored**

```bash
git status  # data/ should not appear
```

---

### Task 16: Push to Remote

**Step 1: Verify all files are committed**

```bash
cd S:/Workspaces/features
git status
git log --oneline
```

**Step 2: Push to GitHub**

```bash
git branch -M main
git push -u origin main
```

**Step 3: Verify**

```bash
git log --oneline
git remote -v
```

---

### Task 17: Verify Workspace

**Step 1: Count files to verify completeness**

```bash
cd S:/Workspaces/features

echo "=== Docs ==="
find docs/ -type f | wc -l

echo "=== Modules ==="
find modules/ -type f | wc -l

echo "=== Deliveries ==="
find deliveries/ -type f | wc -l

echo "=== Audits ==="
find audits/ -type f | wc -l

echo "=== Scripts ==="
find scripts/ -type f | wc -l
```

**Step 2: Verify git is clean and tracking expected files**

```bash
git status
git log --oneline --stat
```

**Step 3: Spot-check a few copied files match originals**

```bash
diff "S:/Modelling/Docs/Mick/m17_chaosinterference_module_spec_v1_1_csharp.html" "S:/Workspaces/features/docs/specs/m17_chaosinterference_module_spec_v1_1_csharp.html"
diff "S:/Modelling/Docs/Mick/Audits/xfin_leakage_audit.csv" "S:/Workspaces/features/audits/xfin_leakage_audit.csv"
```

Expected: No diff output (files identical).
