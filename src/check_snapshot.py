"""Reconcile the frozen CFPB snapshot and its Power BI export."""

import argparse
import hashlib
from pathlib import Path

import duckdb
import pandas as pd


PARTITIONS = {
    "cfpb-2024-01-01_2024-12-31.csv": "902dc67e63a3ccc68fcde4d8e428e1380cc39dddc8ec28defd4ef0b3ed3e312d",
    "cfpb-2025-01-01_2025-06-30.csv": "ea4103f2024d69380c2ef0877aa572b24bc604a383c36f4f8628da96e621f211",
    "cfpb-2025-07-01_2025-12-31.csv": "34579bb82afeb62b0b20ca61d63fb222c1156c9f3eb5ed0967d6912250e1ae4c",
    "cfpb-2026-01-01_2026-08-31.csv": "e0b1c4e60cb1a0b81bc7d368dc13c50e331e006e6238aa6697bf5687898a86cd",
}
DIMENSIONS = ["month", "sub_product", "issue", "sub_issue", "company", "company_response"]
COUNTS = ["complaint_count", "timely_count", "known_timeliness_count"]


def check_sources(raw_dir):
    for name, expected in PARTITIONS.items():
        with (raw_dir / name).open("rb") as source:
            actual = hashlib.file_digest(source, "sha256").hexdigest()
        if actual != expected:
            raise ValueError(f"{name} differs from the recorded API snapshot")


def check_export(parquet, csv_file):
    with duckdb.connect() as database:
        complaints = database.read_parquet(str(parquet)).select(
            "complaint_id, date_received, sub_product, issue, sub_issue, company, "
            "company_response, timely_response"
        ).df()
    if len(complaints) != 231391 or complaints["complaint_id"].nunique() != 231391:
        raise ValueError("The cleaned snapshot must contain 231,391 rows and unique IDs")

    complaints["month"] = pd.to_datetime(complaints["date_received"], utc=True).dt.strftime("%Y-%m-01")
    complaints[DIMENSIONS] = complaints[DIMENSIONS].astype("string")
    complaints["complaint_count"] = 1
    complaints["timely_count"] = complaints["timely_response"].eq("Yes")
    complaints["known_timeliness_count"] = complaints["timely_response"].isin(["Yes", "No"])
    expected = complaints.groupby(DIMENSIONS, dropna=False)[COUNTS].sum()

    export = pd.read_csv(csv_file, dtype={name: "string" for name in DIMENSIONS}, keep_default_na=False,
                         na_values={name: [""] for name in DIMENSIONS})
    observed = export.set_index(DIMENSIONS)[COUNTS]
    try:
        pd.testing.assert_frame_equal(
            expected.sort_index(), observed.sort_index(), check_dtype=False, check_index_type=False
        )
    except AssertionError as error:
        raise ValueError("At least one dashboard aggregate differs from the cleaned records") from error

    month = export["month"]
    store = export["sub_product"].eq("Store credit card")
    january = month.eq("2024-01-01")
    checks = {
        "All months": (month.notna(), (231391, 229863, 231391)),
        "January 2024": (january, (5247, 5244, 5247)),
        "May 2026": (month.eq("2026-05-01"), (7920, 7747, 7920)),
        "Store credit card": (store, (25686, 25332, 25686)),
        "January 2024 store credit card": (january & store, (645, 644, 645)),
    }
    for label, (mask, expected_totals) in checks.items():
        totals = tuple(export.loc[mask, COUNTS].sum())
        if totals != expected_totals:
            raise ValueError(f"{label}: expected {expected_totals}, received {totals}")
        count, timely, known = totals
        print(f"{label}: {count:,} complaints, {timely / known:.2%} timely")
    print(f"Reconciled {len(observed):,} Power BI groups across {month.nunique()} months.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw-dir", type=Path, default=Path("data/raw"))
    parser.add_argument("--parquet", type=Path, default=Path("data/processed/complaints.parquet"))
    parser.add_argument("--csv", type=Path, default=Path("data/processed/cfpb_powerbi.csv"))
    args = parser.parse_args()
    try:
        check_sources(args.raw_dir)
        check_export(args.parquet, args.csv)
    except (OSError, ValueError, duckdb.Error) as error:
        parser.exit(1, f"Snapshot check failed: {error}\n")


if __name__ == "__main__":
    main()
