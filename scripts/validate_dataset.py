#!/usr/bin/env python3
"""Basic validation checks for the catchment-scale attribution dataset.

Run from the repository root:

    python scripts/validate_dataset.py
"""

from pathlib import Path
import csv
import sys

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "S1_Catchment_Stats.csv"
REP = ROOT / "data" / "Representative_Catchments.csv"

REQUIRED_COLUMNS = [
    "catchment_id",
    "catchment_name_en",
    "lake_storage_change_gt_yr",
    "ground_ice_meltwater_gt_yr",
    "ground_ice_contribution_pct",
    "glacier_meltwater_gt_yr",
    "glacier_contribution_pct",
    "recharge_type",
]

def main():
    errors = []

    if not DATA.exists():
        errors.append(f"Missing file: {DATA}")
    else:
        with DATA.open(encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
            if missing:
                errors.append(f"Missing columns in S1_Catchment_Stats.csv: {missing}")
            rows = list(reader)
            if len(rows) == 0:
                errors.append("S1_Catchment_Stats.csv contains no data rows.")
            ids = [r.get("catchment_id", "") for r in rows]
            if len(ids) != len(set(ids)):
                errors.append("Duplicate catchment_id values found.")

    if not REP.exists():
        errors.append(f"Missing file: {REP}")

    if errors:
        print("Validation failed:")
        for e in errors:
            print(f"- {e}")
        sys.exit(1)

    print("Validation passed.")

if __name__ == "__main__":
    main()
