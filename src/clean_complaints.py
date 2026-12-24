"""Clean CFPB filtered exports and write a validated complaint-level Parquet file."""

import argparse
import json
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb
import pandas as pd


COLUMNS = {
    "Date received": "date_received",
    "Product": "product",
    "Sub-product": "sub_product",
    "Issue": "issue",
    "Sub-issue": "sub_issue",
    "Company public response": "company_public_response",
    "Company": "company",
    "State": "state",
    "ZIP code": "zip_code",
    "Tags": "tags",
    "Submitted via": "submitted_via",
    "Date sent to company": "date_sent_to_company",
    "Company response to consumer": "company_response",
    "Timely response?": "timely_response",
    "Complaint ID": "complaint_id",
}


def clean_partition(path):
    frame = pd.read_csv(path, encoding="utf-8-sig", dtype="string", keep_default_na=False)
    if set(frame.columns) != COLUMNS.keys() or not isinstance(frame.index, pd.RangeIndex):
        raise ValueError(f"Unexpected CSV schema in {path.name}")

    frame = frame.rename(columns=COLUMNS)[list(COLUMNS.values())]
    for column in frame:
        frame[column] = frame[column].str.strip().replace({"": pd.NA, "None": pd.NA})

    for column in ("date_received", "date_sent_to_company"):
        values = frame[column].dropna()
        if not values.str.contains(r"(?:Z|[+-][0-9]{2}:[0-9]{2})$", regex=True).all():
            raise ValueError(f"Missing explicit timezone in {column} in {path.name}")
        frame[column] = pd.to_datetime(frame[column], format="ISO8601", utc=True)

    return frame


def check_dataset(frame, start, end, expected_rows):
    if len(frame) != expected_rows:
        raise ValueError(f"Expected {expected_rows:,} rows, received {len(frame):,}")

    ids = frame["complaint_id"]
    if not ids.str.fullmatch(r"[0-9]+", na=False).all() or ids.duplicated().any():
        raise ValueError("Expected one unique digits-only complaint ID per row across all files")

    required = ["date_received", "product", "sub_product", "issue", "company"]
    null_counts = frame[required].isna().sum()
    if null_counts.any():
        raise ValueError(f"Missing essential values: {null_counts[null_counts > 0].to_dict()}")
    if set(frame["product"]) != {"Credit card"}:
        raise ValueError("Expected only the exact CFPB product Credit card")

    days = pd.DatetimeIndex(frame["date_received"].dt.normalize().unique()).sort_values()
    if not days.equals(pd.date_range(start, end, tz="UTC")):
        raise ValueError("Received dates do not cover the requested UTC range exactly")

    if not set(frame["timely_response"].dropna()) <= {"Yes", "No"}:
        raise ValueError("Found a timely-response value outside Yes, No, or missing")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_files", nargs="+", type=Path)
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    parser.add_argument("--expected-rows", type=int, required=True)
    parser.add_argument("--output", type=Path, default=Path("data/processed/complaints.parquet"))
    args = parser.parse_args()
    if args.start > args.end or args.expected_rows < 1:
        parser.error("Provide an ordered date range and a positive expected row count.")

    try:
        partitions = [clean_partition(path) for path in args.csv_files]
        complaints = pd.concat(partitions, ignore_index=True)
        check_dataset(complaints, args.start, args.end, args.expected_rows)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=args.output.parent) as staging:
            target = Path(staging) / args.output.name
            with duckdb.connect() as database:
                database.from_df(complaints).write_parquet(str(target))
            target.replace(args.output)
    except (OSError, ValueError, duckdb.Error) as error:
        parser.exit(1, f"Cleaning failed: {error}\n")

    missing = complaints.isna().sum()
    print(json.dumps({
        "output": str(args.output),
        "rows": len(complaints),
        "unique_complaints": int(complaints["complaint_id"].nunique()),
        "source_rows": {str(path): len(frame) for path, frame in zip(args.csv_files, partitions)},
        "missing_by_field": {column: int(count) for column, count in missing.items() if count},
    }, indent=2))


if __name__ == "__main__":
    main()
