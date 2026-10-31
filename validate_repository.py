#!/usr/bin/env python3
"""Basic repository QA: CSV readability, duplicate headers, null/row counts."""
from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parents[1]
failed = False
for path in sorted((BASE / "data").rglob("*.csv")):
    try:
        df = pd.read_csv(path)
        duplicate_cols = df.columns[df.columns.duplicated()].tolist()
        print(f"{path.relative_to(BASE)} | rows={len(df)} cols={len(df.columns)} nulls={int(df.isna().sum().sum())}")
        if duplicate_cols:
            print(f"  ERROR duplicate columns: {duplicate_cols}")
            failed = True
    except Exception as e:
        print(f"ERROR {path}: {e}")
        failed = True
raise SystemExit(1 if failed else 0)
