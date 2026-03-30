# Mick's Feature Engineering Workspace — Design

**Date:** 2026-03-30
**Author:** Heath + Claude
**Status:** Approved

## Purpose

Set up `S:\Workspaces\features` as a structured VS Code workspace for Mick (feature engineer) to replace his unorganized dump at `S:\Modelling\Docs\Mick`. Mick works in Python, delivers parquet files and module spec HTMLs. Heath integrates features into the C# puntX codebase.

## Approach

Structured Python workspace (Approach A). Single VS Code root, organized by purpose, git-tracked with large binaries excluded.

## Directory Structure

```
S:\Workspaces\features\
├── .vscode/
├── docs/
│   ├── plans/                          # Design docs
│   ├── specs/                          # Module spec HTMLs (m16-m26)
│   ├── references/                     # Architecture, registries, roadmaps, recovery docs
│   ├── integration/                    # Heath integration briefs
│   └── research/                       # Exploratory ideas (Pluribus, AlphaRace, xFin, etc.)
├── modules/
│   ├── m25_composite_pace/             # M25 CompositePaceStructure
│   ├── m26_box_priors/                 # M26 BoxPriors
│   ├── m27_structural_state/           # M27 StructuralState
│   ├── m28_meta_confidence/            # M28 MetaConfidence
│   ├── m29_market/                     # M29 Market Module (5 spec variants)
│   ├── m30_weather/                    # M30 Weather (sub-modules: m30b, m30d, m30e, m30f, m30w2)
│   ├── alpharace/                      # AlphaRace exploratory
│   ├── _template/                      # Starter template for new modules
│   └── _standalone_features/           # Parquets not tied to a specific module (~45 files)
├── deliveries/                         # Heath delivery parquets (8 HEATH_DELIVERY files)
├── audits/                             # Audit CSVs + forensic sweep outputs
│   └── forensic_sweep/
├── scripts/                            # Standalone utility scripts
├── notebooks/                          # Jupyter exploration notebooks
├── data/                               # Symlink -> S:\Modelling\Datasets
├── .gitignore
├── requirements.txt
└── dog-features.code-workspace
```

## File Mapping from S:\Modelling\Docs\Mick

All files copied (not moved). Originals stay at S:\Modelling\Docs\Mick until eventual migration.

### docs/specs/
- m16_raceshapeengine_module_spec_v1_1.html (+ csharp variant)
- m17_chaosinterference_module_spec_v1_1_csharp.html
- m18_fatiguerecovery_module_spec_v1_1_csharp.html
- m19_opponentstrength_module_spec_v1_1_csharp.html
- m20_rolearchetypes_module_spec_v1_1_csharp.html
- m21_executiondelta_module_spec_v1_1_csharp.html
- m22_tracktransferability_module_spec_v1_1_csharp.html
- m23_pacestatelatent_module_spec_v1_1_csharp.html
- m24_firststarter_module_spec_v1_1_csharp.html
- m25_completion_pack.html
- m26_boxpriorspack_module_spec_v1_1_csharp.html

### docs/references/
- skynetdogs_feature_build_roadmap_v1_1.html (+ csharp variant)
- skynetdogs_master_feature_registry.html
- skynetdogs_master_feature_inventory_v1_1.html
- skynetdogs_feature_universe_map.html
- skynet_dogs_architecture_v1.5.html
- SkynetDogs_Phase2_Architecture.html
- master_feature_manifest.csv (+ final)
- SkynetDogs_Master_Feature_Registry.csv
- skynetdogs_full_engineering_blueprint.html
- skynetdogs_recovery_commands_pack_v1_1_csharp.html
- skynetdogs_recovery_docs_index_v1_1_csharp.html
- skynetdogs_future_module_docs_index_v1_1_csharp.html
- skynetdogs_master_feature_recovery_register_v1_1_csharp.html
- skynetdogs_integration_sequence_post_m24_v1_1_csharp.html
- skynetdogs_family_gap_audit_v1_1_csharp.html

### docs/integration/
- HEATH_INTEGRATION_BRIEF_V1_5.html (+ FINAL, PRODUCTION, PRODUCTION_MCv3 variants)
- HEATH_FINAL_INTEGRATION_PACK_v15_plus.html
- skynetdogs_v1.5_heath_integration_brief.html
- SkynetDogs_V3_Integration_Brief.html
- heaths_phase2_wire_list.csv

### docs/research/
- AI Game Solving Deep Dive.txt
- Claude Game Solving Module Ideas.txt
- Pluribus Protocol.txt
- What is Pluribus.txt
- SkynetDogs_Pluribus_Protocol_Implementation_Handoff.html
- SkynetDogs_Race_Simulation_Visual_OnePager.pdf
- SkynetDogs_Counterfactual_Superset_Architecture_Pack.html
- SkynetDogs_Counterfactual_V1_Implementation_Checklist.html
- compounding_edge.html
- alpharace-value_head.html
- xg_deck.html
- xfin_final_module_pack.html
- SkynetDogs_xFin_Module_Spec.html
- skynetdogs_deepmind_highlevel.py
- SkynetDogs_M10_WAdj_TrueSkill.html

### modules/ (with associated files)
- m25: CS stub, HeathStyle HTML, PS1 command pack, parquet
- m26: CS stub, parquet
- m27: CS stub, parquet
- m28: CS stub
- m29: 5 spec/engineering HTMLs
- m30: 2 spec HTMLs, 2 CS files, 1 Python pipeline, sub-modules with CSVs/parquets
- alpharace: 2 parquets
- _standalone_features: ~45 parquet files (m_*.parquet, mc_*.parquet, etc.)

### deliveries/
- 8 HEATH_DELIVERY_V15_WADJ parquet files

### audits/
- other_bucket_audit.csv, xfin_leakage_audit.csv
- forensic_sweep/: 11 CSV + 1 HTML files

### scripts/
- build_topaz_prior_rebuild_features.py
- skynetdogs_topaz_transfer_list.py
- skynetdogs_unbuilt_module_inventory.py

## Git

- Remote: https://github.com/hkelly999/dogfeatures
- .gitignore: *.parquet, .venv/, __pycache__/, data/, *.pyc, .ipynb_checkpoints/
- CSVs tracked in git
- Copy now, eventual migration (delete S:\Modelling\Docs\Mick originals)

## VS Code Workspace

Extensions: Python, Jupyter, Pylance, Parquet Viewer, Rainbow CSV, HTML Preview
Settings: Python venv interpreter, formatOnSave, explorer exclusions

## Python Environment

requirements.txt: pandas, pyarrow, jupyter, numpy, scikit-learn, matplotlib

## Module Template

modules/_template/ contains:
- README.md (module name, purpose, feature list, delivery status)
- build_features.py (main feature builder)
- explore.ipynb (exploration notebook)
