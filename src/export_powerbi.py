"""Export DuckDB aggregates as a CSV for Power BI Desktop."""

import argparse
from pathlib import Path
from tempfile import TemporaryDirectory

import duckdb


METRICS_SQL = Path(__file__).resolve().parents[1] / "sql" / "dashboard_metrics.sql"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("data/processed/complaints.parquet"))
    parser.add_argument("--output", type=Path, default=Path("data/processed/cfpb_powerbi.csv"))
    args = parser.parse_args()

    try:
        with duckdb.connect() as database:
            database.read_parquet(str(args.input)).create_view("complaints")
            metrics = database.sql(METRICS_SQL.read_text(encoding="utf-8"))
            metrics.create_view("powerbi_metrics")
            source_totals = database.sql("""
                SELECT count(*),
                       count(*) FILTER (WHERE timely_response = 'Yes'),
                       count(*) FILTER (WHERE timely_response IN ('Yes', 'No'))
                FROM complaints
            """).fetchone()
            export_totals = database.sql("""
                SELECT sum(complaint_count), sum(timely_count), sum(known_timeliness_count)
                FROM powerbi_metrics
            """).fetchone()
            if source_totals != export_totals or source_totals[0] == 0:
                raise ValueError("Metric totals did not reconcile to the complaint table")
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with TemporaryDirectory(dir=args.output.parent) as staging:
                target = Path(staging) / args.output.name
                metrics.write_csv(str(target), header=True)
                target.replace(args.output)
    except (OSError, ValueError, duckdb.Error) as error:
        parser.exit(1, f"Export failed: {error}\n")

    print(f"Exported {source_totals[0]:,} complaints to {args.output}")


if __name__ == "__main__":
    main()
