# CFPB Financial Complaints & Risk Intelligence

I analyzed **231,391 published credit card complaints** to identify which workflows a complaint operations team should investigate. The analysis compares **January–August 2025 with January–August 2026** and uses a CFPB snapshot covering January 2024 through August 2026.

[Case study](reports/case_study.md) · [Executive brief](reports/executive_brief.md) · [SQL analysis](sql/investigate_complaints.sql) · [Power BI setup](powerbi/README.md)

![Static dashboard preview with complaint count, recorded timely-response rate, monthly trend, and leading issues](assets/cfpb_report_preview.png)

This static preview was generated from the validated export. Desktop screenshots verify both KPI states and the combined January 2024 store-card page filter. The full trend and on-canvas slicer interactions still need live Desktop verification.

## What changed across the matched periods

| Published CFPB measure | Jan–Aug 2025 | Jan–Aug 2026 | Change |
| --- | ---: | ---: | ---: |
| Credit card complaints | 59,341 | 65,424 | +10.3% |
| Complaints about purchases on statements | 12,103 | 21,937 | +9,834 |
| Recorded timely-response rate | 99.71% | 98.40% | −1.31 percentage points |

Unresolved purchase disputes accounted for **8,341 of the 9,834** additional complaints about purchases on statements. For a complaint operations team, that makes dispute handling and status communication the first workflow to investigate. Compare repeat contacts, unresolved-case age, and handoff times in the internal dispute and complaint queues.

The timely-response gap narrowed to about **0.39 percentage points** when the analysis restricted both periods to shared company-and-issue groups and weighted the 2026 groups to the 2025 complaint mix. The [executive brief](reports/executive_brief.md) gives the comparison rates and limitations.

## How the analysis was built

| Stage | What to review |
| --- | --- |
| Source and scope | Four CSV partitions from the [CFPB Consumer Complaint Database](https://www.consumerfinance.gov/data-research/consumer-complaints/), using the exact `Credit card` label and a December 18, 2026 retrieval snapshot. The [source manifest](data/README.md) records the filters, counts, and checksums. |
| Python and pandas | [Cleaning pipeline](src/clean_complaints.py) checks schema, dates, and unique IDs and writes one Parquet row per complaint. |
| DuckDB and SQL | [Investigative queries](sql/investigate_complaints.sql) measure matched-period changes, break down issues and reported companies, and check sensitivity to changes in complaint mix. |
| Validation | [Snapshot checker](src/check_snapshot.py) checks source hashes, independently reconciles 52,623 Power BI export groups, and verifies five filter states. The [Colab notebook](notebooks/cfpb_colab.ipynb) contains executed results. |
| Reporting | [Editable Power BI project](powerbi/CFPB.pbip), [case study](reports/case_study.md), and [executive brief](reports/executive_brief.md). |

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

The [data manifest](data/README.md) documents how to retrieve the public records. Raw and processed datasets are excluded from version control.

### Run in Colab

The [Colab notebook](notebooks/cfpb_colab.ipynb) reproduces the archived snapshot and regenerates the Power BI CSV on a CPU runtime. Open the notebook from the Colab starter download and upload its accompanying input ZIP when prompted. The notebook rebuilds the dataset, verifies five dashboard filter states, and reproduces the matched-period results. The output CSV is byte-identical to the verified workspace export. Interactive filter checks use Power BI Desktop.

## Interpretation

The dataset covers published complaints. Issuer comparisons require exposure measures such as active accounts or transaction volume, along with internal complaint records. The recorded timely-response share uses complaints with a known Yes or No indicator as its denominator. Assessing case resolution time, customer satisfaction, or the cause of the observed change requires additional data. See the [CFPB field definitions](https://cfpb.github.io/api/ccdb/fields.html) and [project status](PORTFOLIO_STATE.md) for details.

