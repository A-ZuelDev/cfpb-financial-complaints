# Data provenance and acquisition

**Dataset:** [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/)  
**Published field reference:** [CFPB field documentation](https://cfpb.github.io/api/ccdb/fields.html)

## Initial acquisition task — NOT COMPLETE

Download a small official CSV export filtered to **Credit card** complaints received **January 1–31, 2024**. This is a smoke test only, not the complete dataset.

On acquisition, record:

- Source/download URL and acquisition date/time (including timezone)
- Filters applied and exact date field used
- Original file name, file size, and row count
- Actual column names and inferred dtypes
- Observed product and date values, including out-of-scope rows
- Unique `Complaint ID` count and any duplicates
- Missing-value rates in essential fields
- Warnings about schema changes, data updates, or export limits

**Validation status:** No actual CSV has been acquired or inspected. Field presence, filter correctness, and data quality have not yet been verified.

## Full-period data plan (pending smoke test)

Target January 1, 2024–August 31, 2026. Use official filtered CSV exports, partition by month or other date windows as necessary to fit export limits, and ensure all partitions jointly cover the intended window without gaps or duplicates. Document the extraction recipe and snapshot date so another analyst can reproduce it.

Keep originals in `data/raw/` and any larger cleaned files in `data/processed/`. Both paths are ignored by Git. **Do not commit raw exports, large processed files, private data, or credentials.**

## Attribution and limitations

Source: Consumer Financial Protection Bureau, *Consumer Complaint Database*. Complaint submission and publication processes introduce selection effects; records and categories may be updated. Counts do not establish misconduct or market-adjusted company risk. A timely-response indicator is not resolution duration or customer satisfaction.
