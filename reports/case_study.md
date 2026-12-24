# CFPB credit card complaints case study

## Business question

A complaint operations lead needs to decide which workflows deserve an internal review. I used the CFPB Consumer Complaint Database to ask whether published credit card complaints changed across comparable months and which issue and response patterns warranted investigation.

**Scope:** 231,391 distinct published complaints received from January 2024 through August 2026. The analysis uses the exact CFPB product label `Credit card`. The primary year-over-year comparison uses January–August in both 2025 and 2026.

## Report preview

![Data-backed overview with 231,391 complaints, 99.34% timely, a 32-month trend, and the five leading issues](../assets/cfpb_report_preview.png)

The preview was generated from the verified CFPB export. Power BI Desktop screenshots separately verify the all-month KPI cards and the combined January 2024 store-card page filter. The full monthly line and on-canvas slicers still need to be checked in Desktop.

## Analysis workflow

| Stage | What the project does |
| --- | --- |
| Acquire | Retrieves four date-bounded CFPB CSV partitions and records filters, retrieval dates, counts, and checksums. |
| Validate and clean | Reconciles the source counts, verifies complete date coverage and unique complaint IDs, and preserves identifiers and ZIP codes as text. Normalizes published null markers and parses timestamps in UTC. |
| Analyze | Uses DuckDB to calculate volumes, issue mix, and the share with recorded timely responses among complaints with a known indicator. Compares company-and-issue groups represented in both years to test sensitivity to changes in mix. |
| Communicate | Produces a stakeholder brief, chart, Colab notebook, and an editable Power BI prototype. The CSV and SQL checks and two Desktop KPI states are verified. Live slicer interaction remains open. |

## What the data showed

| January–August measure | 2025 | 2026 |
| --- | ---: | ---: |
| Published credit card complaints | 59,341 | 65,424 |
| Complaints about purchases shown on a statement | 12,103 | 21,937 |
| Recorded timely-response rate | 99.71% | 98.40% |

Reports that a purchase dispute had not been resolved accounted for **8,341 of the 9,834** additional complaints about purchases shown on statements. The recorded timely-response gap narrowed to about **0.39 percentage points** after comparing shared company-and-issue groups and weighting 2026 to the 2025 mix.

![Matched January–August comparisons show higher statement-purchase complaint counts and lower recorded timely-response rates in every month of 2026](../assets/cfpb_matched_months.png)

## Operational decision

Start with purchase-dispute handling and status communication. Review repeat contacts, unresolved-case age, and the handoff into the complaint-response queue. Check whether the patterns persist in internal data using an appropriate denominator, such as active accounts or dispute intake. The published records can surface priorities for review. They cannot establish issuer-level complaint risk or the cause of a change in recorded outcomes.

## Reproduce and review

- Start with the [source manifest](../data/README.md), then run the Python and DuckDB pipeline using the [repository instructions](../README.md).
- Review the [executive brief](executive_brief.md) and [follow-up SQL](../sql/investigate_complaints.sql) for the results and sensitivity checks.
- Open the [Colab notebook](../notebooks/cfpb_colab.ipynb) to review the executed checks and chart. Use the separately distributed input archive to rerun the exact snapshot.
- Open the editable [Power BI project](../powerbi/CFPB.pbip) and follow the [Desktop verification checklist](../powerbi/README.md) for individual and combined slicers.
