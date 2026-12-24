# CFPB Financial Complaints & Risk Intelligence — Portfolio State

**State as of:** December 22, 2026  
**Phase:** Power BI Desktop acceptance and portfolio closeout  
**Original publication target:** December 20, 2026 (revised milestone and publication dates pending)  
**Time budget:** ~5 hours/week  
**Overall status:** Analysis and case study verified. Live Power BI acceptance pending.

## Project objective

Use public CFPB credit-card complaint data to identify trends, recurring consumer-reported issues, company response patterns, and potential complaint-operations priorities for a hypothetical Director of Customer Experience & Complaint Operations at a U.S. credit-card issuer.

## Approved scope

- Credit-card-related published complaints, January 2024–August 2026
- Counts and trends, issue/sub-issue categories, company response categories, and timely-response indicators
- Python/pandas for acquisition and data quality; DuckDB/SQL for metrics; Power BI for one-page dashboard
- 1–2-page executive brief and professional GitHub documentation
- No predictive modeling, narrative sentiment analysis, misconduct rankings, or unadjusted company risk scoring in the MVP

## Completed and verified

- Project goal, stakeholder, research questions, technical design, and nine-week roadmap defined.
- Personal GitHub repository created: [A-ZuelDev/cfpb-financial-complaints](https://github.com/A-ZuelDev/cfpb-financial-complaints).
- GitHub reports the repository is **private** with default branch **main**; owner account has admin and push access.
- Repository starter structure initialized with README, Python .gitignore, minimal dependencies, data provenance instructions, and placeholders for development directories.
- Completed the January 2024 acquisition smoke test on December 18, 2026. Checked all 5,247 rows for schema, dates, product, valid unique IDs, and missingness.
- Completed the full-period acquisition and source inventory on December 18, 2026. Four CFPB CSV partitions reconciled to 231,391 browser matches and 231,391 distinct complaint IDs. The raw CSVs were downloaded for validation and are excluded from version control.
- Added a reusable Python CSV validator and recorded source and validation details.
- Reconciled all five browser CSVs to the API snapshot by complaint ID and field values. The four complete partitions passed cleaning checks with 231,391 rows and unique IDs. The January smoke test was kept separate.
- Implemented and independently verified the DuckDB complaint counts and timeliness numerators and denominators for 52,623 groups across 32 months. The Power BI import and DAX check values are documented in [Power BI setup](powerbi/README.md).

- Ran the first matched January–August comparison and independently reconciled every output with the source CSVs. See [first review](reports/first_review.md).
- Authored an editable Power BI prototype with an overview page, model, measures, and slicers. Report definitions and field bindings were validated. The overview rendered in Desktop. The full-period line and on-canvas interactions still need a live check.

- Completed the issue, month, and company follow-up. Independently reconciled all six analysis outputs against the raw snapshot. Checked the documented CFPB form effective dates and tested whether the results hold within comparable company-and-issue groups.
- Drafted the [executive brief](reports/executive_brief.md) and created a monthly comparison chart. Added expected Power BI values for both individual slicers and their combined selection.

- Completed the [portfolio case study](reports/case_study.md) using the verified data, scope, findings, and operational recommendation.
- Executed all cells of the [Colab notebook](notebooks/cfpb_colab.ipynb) locally in IPython using the archived snapshot. All five dashboard totals passed, and the regenerated Power BI CSV matched the previous export byte for byte. A fresh hosted Colab CPU run also verified all six cells and five aggregate checks.

- Verified the all-month KPI cards and the combined January 2024 store-card page filter from Power BI Desktop screenshots. Built a [data-backed preview](assets/cfpb_report_preview.png) showing the verified full-period trend and issue ranking.

- Added a snapshot checker for source checksums, all 52,623 export groups, and the five dashboard filter states. Rebuilt the CSV during the audit and matched the verified export byte for byte.
- Increased the display area of both native dropdowns in the report source and documented Desktop recovery steps. The updated report source still needs live Desktop acceptance.

## Data source validation status

- Official source identified: https://www.consumerfinance.gov/data-research/consumer-complaints/
- Documentation identified: https://cfpb.github.io/api/ccdb/fields.html
- [Data manifest](data/README.md) records the exact product and date filters, source URLs, file sizes, SHA-256 checksums, counts, schema, and missingness.
- Source filters use `Product = Credit card` and inclusive `Date received` windows. Dates were checked in UTC.
- The full snapshot passed date coverage, common-schema, and cross-partition ID uniqueness checks. Optional fields contain the literal `None`.

## Pending work

1. Open the updated Power BI source on Windows and verify the full monthly line and individual and combined canvas slicer interactions.
2. Review the draft PR and decide where to share the case study.

## Methodological constraints

- Published complaints are self-selected and not representative of all cardholders.
- Complaint volume does not prove misconduct and is not adjusted for company size/customer counts.
- Use matched time windows for partial-year comparisons.
- CFPB response timeliness is an indicator, not exact complaint resolution duration or satisfaction.
- Preserve data provenance, report missingness, test duplicate IDs, and flag publication/update effects.
- Only label results or milestones complete after reproducing and verifying them.

## Next development action

Review the case study and executive brief for portfolio use. For live Desktop acceptance, restore the monthly chart across all periods and check the two report-canvas slicers against the recorded values.

## Repository initialization verification

**Repository configuration verified October 16, 2026:** `A-ZuelDev/cfpb-financial-complaints` is private, accessible with admin/push rights, and uses `main` as its default branch. Starter documentation and placeholder directories were committed directly to `main` using the connected GitHub integration. Refer to GitHub's commit history for the immutable commit SHA and file inventory.
