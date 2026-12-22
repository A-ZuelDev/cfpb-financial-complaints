# CFPB Financial Complaints & Risk Intelligence

**Status:** Analysis and case study verified. Live Power BI interactions pending.  
**Current milestone:** Power BI Desktop acceptance and portfolio closeout  
**Original publication target:** December 20, 2026 (revised date pending)

## Overview

This project investigates publicly reported credit-card complaints in the U.S. Consumer Financial Protection Bureau (CFPB) Consumer Complaint Database. It aims to identify trends, recurring consumer-reported issues, response patterns, and potential operational areas for further investigation. The project is designed as a reproducible analytics case study using Python, SQL, and Power BI.

The December 18, 2026 snapshot contains 231,391 published complaints. The reproducible cleaning pipeline and first DuckDB dashboard metrics are verified. Published complaints rose 10.3% across matched January–August windows from 2025 to 2026, while recorded timeliness declined from 99.71% to 98.40%. The executive brief and Power BI project are available for review. The [portfolio case study](reports/case_study.md) provides a concise overview for hiring reviewers.

## Business problem and stakeholder

A **hypothetical Director of Customer Experience & Complaint Operations at a U.S. credit-card issuer** wants to prioritize operational reviews and understand how publicly reported complaint themes and response outcomes change over time. Analyses will support *investigation priorities*, not allegations of misconduct or causal claims.

### Research questions

1. How has the volume of published credit-card complaints changed over time?
2. Which issue and sub-issue categories are most common, and how has their composition changed?
3. How do published complaint counts and issue profiles vary across reported companies, without treating counts as market-adjusted risk?
4. How do company response categories vary by issue and period?
5. What proportion of complaints are recorded as having timely responses, and where do patterns warrant closer review?

## Data source and attribution

**Source:** Consumer Financial Protection Bureau (CFPB), [Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/).  
**Documentation:** [CFPB database/API field reference](https://cfpb.github.io/api/ccdb/fields.html).

The acquired data covers **January 1, 2024 through August 31, 2026** and uses CFPB’s exact `Credit card` product filter. Four filtered CSVs matched the website counts and passed initial schema, date, and identifier checks.

Download official complaint records using CFPB's public database filters and CSV export. If an export is too large, partition the requested window into smaller date ranges, then document and verify coverage and duplicates when consolidating. Save original downloaded CSV files under `data/raw/`, which is ignored by Git. The [data manifest](data/README.md) records search and CSV links, filters, retrieval times, row counts, checksums, and validation results.

## Approved project scope

- **Product:** `Credit card` complaint records in the acquired exports
- **Period:** January 2024–August 2026
- **Measures:** Published complaint volume, issue/sub-issue composition, company response categories, and CFPB timely-response indicators
- **Methods:** Data-quality assessment, descriptive analysis, appropriate time-period and proportion comparisons
- **Deliverables:** Reproducible Python and DuckDB SQL, a one-page Power BI dashboard, a 1–2-page executive brief, and documentation

Out of scope for the initial release: predictive models, narrative sentiment analysis, misconduct rankings, market-share-adjusted institution risk scores, and automated refresh infrastructure.

## Technical architecture

1. **CFPB CSV export** → obtain source records and record acquisition parameters.
2. **Python / pandas** → profile, validate, clean, and document the analytical dataset.
3. **DuckDB / SQL** → reproducible complaint, issue, response, and timeliness aggregations.
4. **Power BI** → interactive stakeholder-facing dashboard built from reviewed aggregates/cleaned data.
5. **Markdown / GitHub** → methods, decisions, executive recommendations, screenshots, and project narrative.

```text
.
├── README.md
├── PORTFOLIO_STATE.md
├── requirements.txt
├── data/README.md
├── src/
├── notebooks/
├── sql/
├── powerbi/
├── assets/
└── reports/
```

The project deliberately avoids a production database server, orchestration layer, and CI/CD during the MVP.

## Deliverables and verification

| Deliverable | Status |
| --- | --- |
| [Data acquisition and validation](data/README.md) | Four archived CSVs checked against the manifest. The export reconciles to 231,391 unique complaints across 32 months. |
| [DuckDB analysis](reports/first_review.md) and [executive brief](reports/executive_brief.md) | Matched-period findings and sensitivity checks reproduced from the archived snapshot. |
| [Portfolio case study](reports/case_study.md) | Start here for the business question, findings, and recommended operational follow-up. |
| [Power BI report](powerbi/README.md) | All five filter states verified against the source data. Desktop screenshots confirm the full-snapshot KPI cards and the combined January 2024 store-card page filter. |

The remaining acceptance check is in Power BI Desktop. Refresh the updated project, verify that the trend shows all 32 months with both slicers cleared, then verify that both KPI cards and both charts respond to the on-canvas date and sub-product slicers.

## Reproducing the analysis

Use the four full-period CSVs in the [data manifest](data/README.md). Save them with the listed names under `data/raw/`. The separate January smoke test is already covered by the 2024 partition.

```bash
python -m venv .venv
# macOS/Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

From the repository root in the activated environment:

```bash
python src/clean_complaints.py data/raw/cfpb-2024-01-01_2024-12-31.csv data/raw/cfpb-2025-01-01_2025-06-30.csv data/raw/cfpb-2025-07-01_2025-12-31.csv data/raw/cfpb-2026-01-01_2026-08-31.csv --start 2024-01-01 --end 2026-08-31 --expected-rows 231391
python src/export_powerbi.py
python src/check_snapshot.py
```

The build produces a complaint-level Parquet file and a grouped Power BI CSV under `data/processed/`. The snapshot checker verifies the four archived API CSV hashes, independently reconciles each export group, and checks five report filter totals. A current CFPB download may differ from the recorded December 18 export. Use the archived inputs to reproduce this exact snapshot. Open [the Power BI project](powerbi/CFPB.pbip) following the [setup and check values](powerbi/README.md). Run [the follow-up SQL](sql/investigate_complaints.sql) in DuckDB from the repository root to reproduce the executive brief.

Raw and processed datasets are intentionally excluded from version control; the published repository will document how to retrieve the public data instead of redistributing large local copies.

### Run in Colab

The [Colab notebook](notebooks/cfpb_colab.ipynb) reproduces the archived snapshot and regenerates the Power BI CSV on a CPU runtime. Open the notebook from the Colab starter download and upload its accompanying input ZIP when prompted. The notebook rebuilds the dataset, verifies five dashboard filter states, and reproduces the matched-period results. The output CSV is byte-identical to the verified workspace export. Interactive filter checks use Power BI Desktop.

## Dataset and inference limitations

- Complaints are **consumer-submitted and published subject to CFPB criteria**; counts are not a population-representative measure of harm.
- A complaint does **not** prove company misconduct, error, or a legal violation.
- Complaint counts are not adjusted for each company's customer base, product usage, or market share, and must not be used as standalone relative-risk rankings.
- Publication timing, processing, categorization, and revisions can affect observed comparisons; a retrieval snapshot and data-quality checks are necessary.
- The timely-response field is a published indicator, **not a direct measure of customer satisfaction or exact time to final resolution**.
- Partial-year comparisons must use aligned windows (for example, January–August 2026 versus January–August 2025), and analytical claims must distinguish observation from causal inference.
- The source manifest records audited missingness and the executive brief documents the form-version check. The October 2026 form update falls outside the comparison period.

## Roadmap

| Week | Original dates (2026) | Planned milestone |
| --- | --- | --- |
| 1 | Oct 19–25 | Foundation, repository, official sample smoke test |
| 2 | Oct 26–Nov 1 | Full-range acquisition and source inventory |
| 3 | Nov 2–8 | Cleaning and documented data-quality checks |
| 4 | Nov 9–15 | SQL aggregations and metric definitions |
| 5 | Nov 16–22 | Exploratory analysis and candidate insights |
| 6 | Nov 23–29 | Power BI minimum viable dashboard |
| 7 | Nov 30–Dec 6 | Dashboard refinement and quality review |
| 8 | Dec 7–13 | Executive analysis and recommendations |
| 9 | Dec 14–20 | README, portfolio review, final publication |

**Time budget:** approximately five hours per week. The project prioritizes a verified minimum viable deliverable over optional features.

## Project tracking

See [PORTFOLIO_STATE.md](PORTFOLIO_STATE.md) for the current milestone, verified work, blockers, and next action. Claims of completed work will be added only after real execution and review.
