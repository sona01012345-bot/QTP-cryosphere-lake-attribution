#!/usr/bin/env python3
"""Reproduce regional summary values from S1_Catchment_Stats.csv.

This script uses only the Python standard library.
Run from the repository root:

    python scripts/reproduce_summary_tables.py
"""

from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "S1_Catchment_Stats.csv"

def to_float(value):
    if value is None:
        return 0.0
    s = str(value).strip()
    if s == "":
        return 0.0
    try:
        return float(s)
    except ValueError:
        return 0.0

def main():
    rows = list(csv.DictReader(DATA.open(encoding="utf-8-sig")))
    lake = sum(to_float(r.get("lake_storage_change_gt_yr")) for r in rows)
    ground = sum(to_float(r.get("ground_ice_meltwater_gt_yr")) for r in rows)
    glacier = sum(to_float(r.get("glacier_meltwater_gt_yr")) for r in rows)

    ground_pct = ground / lake * 100 if lake else float("nan")
    glacier_pct = glacier / lake * 100 if lake else float("nan")
    cryo_pct = (ground + glacier) / lake * 100 if lake else float("nan")

    print("Regional summary reproduced from S1_Catchment_Stats.csv")
    print(f"Lake storage increase: {lake:.3f} Gt yr^-1")
    print(f"Potential ground-ice meltwater equivalent: {ground:.3f} Gt yr^-1 ({ground_pct:.2f}%)")
    print(f"Glacier meltwater equivalent: {glacier:.3f} Gt yr^-1 ({glacier_pct:.2f}%)")
    print(f"Cryospheric sources together: {ground + glacier:.3f} Gt yr^-1 ({cryo_pct:.2f}%)")

if __name__ == "__main__":
    main()
