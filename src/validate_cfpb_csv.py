"""Check one CFPB filtered CSV before consolidating the full dataset."""

import argparse
import csv
import json
from collections import Counter
from datetime import date, datetime, timezone
from pathlib import Path


REQUIRED_COLUMNS = {
    "Complaint ID",
    "Date received",
    "Product",
    "Sub-product",
    "Issue",
    "Sub-issue",
    "Company",
    "Company response to consumer",
    "Timely response?",
}
REQUIRED_VALUES = REQUIRED_COLUMNS - {"Sub-issue"}


def profile_csv(path, start, end):
    missing = Counter()
    products = Counter()
    sub_products = Counter()
    timely = Counter()
    ids = set()
    received_days = set()
    row_count = invalid_ids = duplicate_ids = invalid_dates = outside_window = 0

    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        columns = reader.fieldnames or []
        absent = REQUIRED_COLUMNS.difference(columns)
        if absent:
            raise ValueError(f"Missing columns: {', '.join(sorted(absent))}")
        if len(set(columns)) != len(columns):
            raise ValueError("Duplicate column names")

        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"Wrong number of fields near line {reader.line_num}")
            row_count += 1
            values = {column: value.strip() for column, value in row.items()}
            missing.update(column for column, value in values.items() if value in {"", "None"})
            products[values["Product"]] += 1
            sub_products[values["Sub-product"]] += 1
            timely[values["Timely response?"]] += 1

            complaint_id = values["Complaint ID"]
            if complaint_id.isascii() and complaint_id.isdecimal():
                if complaint_id in ids:
                    duplicate_ids += 1
                ids.add(complaint_id)
            else:
                invalid_ids += 1

            try:
                timestamp = datetime.fromisoformat(values["Date received"])
                if timestamp.tzinfo is None:
                    raise ValueError("Expected an explicit timezone")
                received = timestamp.astimezone(timezone.utc).date()
            except ValueError:
                invalid_dates += 1
                continue
            received_days.add(received)
            if not start <= received <= end:
                outside_window += 1

    return {
        "rows": row_count,
        "columns": columns,
        "missing": {column: missing[column] for column in columns},
        "products": products,
        "sub_products": sub_products,
        "timely_response_values": timely,
        "unique_valid_ids": len(ids),
        "duplicate_ids": duplicate_ids,
        "invalid_ids": invalid_ids,
        "invalid_dates": invalid_dates,
        "out_of_range_rows": outside_window,
        "distinct_received_days": len(received_days),
        "first_received_day": min(received_days).isoformat() if received_days else None,
        "last_received_day": max(received_days).isoformat() if received_days else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--start", type=date.fromisoformat, required=True)
    parser.add_argument("--end", type=date.fromisoformat, required=True)
    parser.add_argument("--expected-rows", type=int, required=True)
    args = parser.parse_args()
    if args.start > args.end or args.expected_rows <= 0:
        parser.error("Provide an ordered date range and a positive expected row count.")
    try:
        profile = profile_csv(args.csv_file, args.start, args.end)
    except (OSError, UnicodeError, ValueError, csv.Error) as error:
        parser.exit(1, f"CSV validation failed: {error}\n")

    checks = {
        "expected_row_count": profile["rows"] == args.expected_rows,
        "credit_card_only": set(profile["products"]) == {"Credit card"},
        "valid_unique_ids": not (profile["invalid_ids"] or profile["duplicate_ids"]),
        "received_dates_in_range": not (profile["invalid_dates"] or profile["out_of_range_rows"]),
        "essential_values_present": not any(profile["missing"][column] for column in REQUIRED_VALUES),
        "recognized_timely_response": set(profile["timely_response_values"]) <= {"Yes", "No"},
    }
    print(json.dumps({"checks": checks, **profile}, indent=2))
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
