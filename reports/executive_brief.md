# Credit card complaint operations review

**Audience** · Director of Customer Experience and Complaint Operations at a U.S. card issuer  
**Decision** · Which complaint workflows warrant an internal review?  
**Evidence** · CFPB public snapshot retrieved December 18, 2026. The comparison uses complaints received January–August in both 2025 and 2026.

## Findings

| Published CFPB measure | Jan–Aug 2025 | Jan–Aug 2026 | Change |
| --- | ---: | ---: | ---: |
| Credit card complaints | 59,341 | 65,424 | +10.3% |
| Complaints about purchases on statements | 12,103 | 21,937 | +9,834 |
| Complaints recorded as untimely | 171 | 1,045 | +874 |
| Recorded timely-response rate | 99.71% | 98.40% | −1.31 percentage points |

**Start with the statement-purchase dispute workflow.** Complaints in this issue category rose in all eight matched months. Reports that a company had not resolved a purchase dispute accounted for 8,341 of the 9,834 additional complaints in the category. The three largest increases by reported company label explain 4,410 of the net increase, about 45%. The rise spans multiple companies. CFPB documents the same purchase-dispute issue during the comparison period. The documented October 2026 form change took effect after the last date in the analysis.

**Review response queues alongside dispute handling.** Every matched month also had a lower recorded timely-response rate in 2026. May 2026 had the lowest monthly rate in the 2026 comparison window, at 97.82% across 7,920 complaints. Three reported company labels account for 739 of the net 874 additional untimely records. That concentration helps focus a follow-up review. Issuer-level conclusions would require internal records, operational context, and exposure data.

![Two line charts compare statement-purchase complaints and recorded timely-response rates by month in 2025 and 2026](../assets/cfpb_matched_months.png)

## What to do first

| Owner | Action | Internal evidence to check |
| --- | --- | --- |
| Disputes operations | Review recent purchase-dispute cases for repeated contacts and delayed status updates. | Transaction-dispute intake, acknowledgement dates, repeat contacts, and closure reasons. |
| Complaint operations | Compare queue aging and handoff delays in May with other months. | Assignment history, due dates, escalations, and response timestamps. |
| Analytics | Validate the comparison using the issuer’s own exposure and case mix. | Active accounts or transactions, complaint and dispute denominators, and product mix. |

## How to interpret the comparison

Among 1,015 company-and-issue groups represented in both periods, reweighting 2026 to the 2025 complaint mix moved the recorded 2026 timely rate from 99.00% to 99.39%. The comparable 2025 rate was 99.78%, leaving a gap of about 0.39 percentage points. The gap remained when restricting the comparison to groups with at least 25 complaints in each period. The share of complaints closed with an explanation also remained higher after reweighting (70.87% in 2026 versus 64.88% in 2025 among shared groups).

The sensitivity check describes the overlapping complaint groups in this snapshot. It leaves out groups lacking a counterpart and cannot account for unobserved differences across complaints. Public counts measure published complaints, and the timely-response field reflects CFPB’s recorded response indicator. Customer prevalence, misconduct, case resolution time, and the causes of the observed changes require other evidence.

[Analysis SQL](../sql/investigate_complaints.sql) · [Snapshot provenance](../data/README.md) · [CFPB field definitions](https://cfpb.github.io/api/ccdb/fields.html) · [2023 complaint form](https://files.consumerfinance.gov/f/documents/cfpb_consumer_complaint_form_product_issue_options_August_2023_FINAL.pdf) · [October 2026 update](https://files.consumerfinance.gov/f/documents/cfpb_consumer-complaint-form-product-issue-options_2026.pdf)
