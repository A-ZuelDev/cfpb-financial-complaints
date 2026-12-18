# First review of published credit-card complaints

The December 18, 2026 CFPB snapshot covers complaints received from January 2024 through August 2026. This review compares January–August in each year so the latest period has the same calendar coverage. The analysis uses `Date received` in UTC, the exact CFPB product label `Credit card`, and one record per Complaint ID.

## Matched-period results

| Received January–August | Published complaints | Known timeliness | Recorded untimely | Recorded timely rate |
| --- | ---: | ---: | ---: | ---: |
| 2024 | 48,836 | 48,836 | 88 | 99.82% |
| 2025 | 59,341 | 59,341 | 171 | 99.71% |
| 2026 | 65,424 | 65,424 | 1,045 | 98.40% |

- **Published volume grew 10.3% in 2026.** The total rose by 6,083 from the matched 2025 period. The label “Problem with a purchase shown on your statement” rose from 12,103 to 21,937, an increase of 9,834. That increase exceeded the net volume change because several other categories declined. In particular, the investigation-process and incorrect credit-report-information categories fell by 5,460 and 4,564, respectively.
- **Recorded timeliness fell 1.31 percentage points.** The 2026 rate was 98.40%, compared with 99.71% in 2025. The count with a recorded `No` increased from 171 to 1,045. This is a separate measure from the company response category named `Untimely response`.
- **The recorded response mix also shifted.** The share closed with explanation rose from 65.26% to 73.62%. The share closed with non-monetary relief fell from 22.38% to 10.10%. These percentages use all complaints in each matched period as their denominator.

## Operational questions to investigate

The [executive brief](executive_brief.md) records the follow-up by month, sub-issue, and reported company. It also compares response behavior within shared company-and-issue groups.

1. **Purchase disputes.** Review the statement-purchase issue by sub-issue, month, and reported company. Check whether shifts in CFPB labels could explain part of the observed change before combining categories or drawing a trend conclusion.
2. **Timeliness.** Identify the months and issue categories that contribute most to the increase in published untimely responses. For an issuer's own operational review, compare the public pattern with internal dispute intake, queue age, and response SLAs.
3. **Response mix.** Check whether the shift in response categories persists within the same issue and company mix. This would separate changes in the composition of published complaints from changes within comparable groups.

Published complaints are self-selected and subject to CFPB publication practices. The snapshot supports descriptions of recorded complaints, issue mix, and responses. Customer and transaction exposure data would be required to estimate issuer-level complaint risk.

## Reproduction

Use [`sql/explore_complaints.sql`](../sql/explore_complaints.sql) from the repository root after building the cleaned Parquet file. Execute all statements in the same DuckDB connection. The three outputs were reconciled row by row against independent counts from the four raw CSVs. See the [data manifest](../data/README.md) for retrieval details and [CFPB field documentation](https://cfpb.github.io/api/ccdb/fields.html) for definitions.
